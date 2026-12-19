"""Исходник jmcpy (Python) -> JSON кода JustMC."""
from __future__ import annotations

import ast
import copy
import difflib
import struct
import functools
import inspect
import io
import json
import keyword
import math
import re

from . import comptime, dsl, nbt, pymethods
from . import placeholders as P
from .inline import InlineFn, InlineMixin, add_inits, constants, import_vars, init_types, is_const_ann, link_enums, \
    link_imports, name as name_node, python_locals, resolve_all
from .literals import CREATE_LIST, CREATE_MAP, MAP_FROM, builds_list, builds_map, dynamic, mentions, room, \
    spreads
from .tree import FIELDS, num_text, walk
from .wrap import WIDEST, fit_lines
from .meta import CLASSES, CONSTRUCTORS, RESERVED_GLOBAL, SCOPES, TYPES, TEXT_PARSINGS, Action, Arg, meta, py_ident
from .consts import EMPTY_DESC, RESULT, TEMP

DEFAULT_SELECTION = '{"type":"default"}'
PARAM_TYPES = {
    "text": "text", "number": "number", "location": "location", "vector": "vector", "item": "item",
    "block": "block", "sound": "sound", "particle": "particle", "potion": "potion", "array": "array",
    "map": "map", "any": "any", "var": "variable",
    "int": "number", "float": "number", "str": "text", "list": "array", "dict": "map",
}
# типы переменных (x: number = 5): проверяются только при сборке, на сервере у переменной типа нет
VAR_TYPES = {"text", "number", "location", "vector", "item", "block", "sound", "particle", "potion", "array",
             "map", "any"}
TYPE_ALIASES = {"int": "number", "float": "number", "str": "text", "list": "array", "dict": "map"}
CTOR_TYPES = {"text": "text", "num": "number", "location": "location", "vector": "vector", "item": "item",
              "block": "block", "sound": "sound", "particle": "particle", "potion": "potion", "array": "array",
              "map": "map"}
# входы действий, куда переменная другого типа точно не годится (в текст годится всё)
STRICT_ARGS = {"number", "location", "vector", "item", "block", "sound", "particle", "potion", "array", "map"}
COMPARE = {
    ast.Eq: "if_variable_equals", ast.NotEq: "if_variable_not_equals", ast.Gt: "if_variable_greater",
    ast.GtE: "if_variable_greater_or_equals", ast.Lt: "if_variable_less", ast.LtE: "if_variable_less_or_equals",
}
SPECIAL_KW = ("select", "_inverted", "_conditional", "_conditional_inverted", "_selection", "_values")


def lit_has(s: str, chars: str) -> bool:
    """В тексте (вне вложенных плейсхолдеров) есть один из символов."""
    return any(isinstance(x, str) and any(c in x for c in chars) for x in P.parse_text(s))


def sig_error(e) -> str:
    """Ошибка inspect.bind по-русски."""
    t = str(e)
    for pat, ru in ((r"missing a required argument: '(\w+)'", r"нет обязательного аргумента \1"),
                    (r"too many positional arguments", "лишние позиционные аргументы"),
                    (r"got an unexpected keyword argument '(\w+)'", r"нет аргумента \1"),
                    (r"multiple values for argument '(\w+)'", r"аргумент \1 задан дважды")):
        m = re.search(pat, t)
        if m:
            return m.expand(ru)
    return t


class CompileError(Exception):
    def __init__(self, msg, node=None, filename="<jmcpy>"):
        self.node = node
        self.errors = [self]  # все ошибки сборки по порядку
        line = getattr(node, "lineno", None)
        super().__init__(f"{filename}:{line}: {msg}" if line else msg)

    @classmethod
    def of(cls, errors: list):
        """Несколько ошибок одной: по строке на каждую."""
        if len(errors) == 1:
            return errors[0]
        e = cls("\n".join(map(str, errors)), errors[0].node)
        e.args = ("\n".join(map(str, errors)),)
        e.errors = errors
        return e


# x.items() / .keys() / .values() - циклы по словарю, не действия
NOT_METHODS = {"items", "keys", "values"}
# значения, координаты которых могут быть переменными: такое значение собирает действие
COMPUTED = {"location": "set_all_coordinates", "vector": "vector"}
# действие, которое меняет готовое число значения на переменную
NUMBER_HINTS = {
    "sound": "variable.set_sound_volume_action(звук, громкость) и variable.set_sound_pitch(звук, тон)",
    "potion": "variable.set_potion_effect_amplifier(эффект, уровень) и "
              "variable.set_potion_effect_duration(эффект, длительность)",
    "item": "variable.set_item_amount(предмет, количество)",
    "particle": "variable.set_particle_amount, set_particle_size и set_particle_spread",
}
NOT_VALUES = set(CLASSES) | {"value", "target", "enums", "event", "placeholder", "action", "call"}


def lines_of(source: str) -> list[str]:
    """Строки текста так, как их считает Python: \\x0c, \\x85 и \\u2028 внутри текста строку не заканчивают."""
    return io.StringIO(source, newline="").readlines()


def _replace_in(root, pick):
    """Заменить в дереве узлы, для которых pick(узел) даёт новый узел; в новые узлы не заходить.
    Обход walk быстрее NodeTransformer: подстановки редки, а дерево большое."""
    for parent in walk(root):
        for field in FIELDS[parent.__class__]:
            value = getattr(parent, field, None)
            if isinstance(value, ast.AST):
                new = pick(value)
                if new is not None:
                    setattr(parent, field, new)
            elif value.__class__ is list:
                for k, x in enumerate(value):
                    if isinstance(x, ast.AST):
                        new = pick(x)
                        if new is not None:
                            value[k] = new


def _clone_at(node, at):
    """Копия выражения с позицией узла at (быстрее deepcopy: в выражении нет общих частей)."""
    if isinstance(node, list):
        return [_clone_at(x, at) for x in node]
    if not isinstance(node, ast.AST):
        return node
    new = type(node)(**{f: _clone_at(v, at) for f, v in ast.iter_fields(node)})
    return ast.copy_location(new, at)


_BLOCKS = ("body", "orelse", "finalbody", "handlers", "cases")


def _replace_where(stmts: list, lines: list[str], rx, pick):
    """_replace_in только в инструкциях, в тексте которых rx что-то находит; в блоки - по одной инструкции."""
    for st in stmts:
        lo, hi = getattr(st, "lineno", None), getattr(st, "end_lineno", None)
        if lo is not None and hi is not None and not rx.search("".join(lines[lo - 1:hi])):
            continue
        blocks = [getattr(st, f) for f in _BLOCKS if isinstance(getattr(st, f, None), list)]
        if not blocks or isinstance(st, (ast.FunctionDef, ast.ClassDef)):
            _replace_in(st, pick)
            continue
        for f, v in ast.iter_fields(st):  # условие, итератор, with-элементы
            if f in _BLOCKS:
                continue
            if isinstance(v, ast.AST):
                holder = ast.Expr(value=v)
                _replace_in(holder, pick)
                setattr(st, f, holder.value)
            elif isinstance(v, list):
                for k, x in enumerate(v):
                    if isinstance(x, ast.AST):
                        holder = ast.Expr(value=x) if isinstance(x, ast.expr) else x
                        _replace_in(holder, pick)
                        if holder is not x:
                            v[k] = holder.value
        for b in blocks:
            for x in b:
                if isinstance(x, (ast.excepthandler, ast.match_case)):
                    _replace_where(x.body, lines, rx, pick)
                    if isinstance(x, ast.excepthandler) and x.type is not None:
                        holder = ast.Expr(value=x.type)
                        _replace_in(holder, pick)
                        x.type = holder.value
            _replace_where([x for x in b if isinstance(x, ast.stmt)], lines, rx, pick)


_WORD = re.compile(r"\w+")
_SCOPE_DOT = re.compile(r"\b(?:line|local|game|save)\s*\.")


def _scope_attrs(tree, source):
    """local.x -> local["x"]: запись через точку - то же, что в скобках (имя-идентификатор)."""
    if not _SCOPE_DOT.search(source):
        return tree

    def pick(n):
        if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id in SCOPES:
            return ast.copy_location(ast.Subscript(value=n.value, slice=ast.copy_location(ast.Constant(n.attr), n),
                                                   ctx=n.ctx), n)
        return None
    _replace_where(tree.body, lines_of(source), _SCOPE_DOT, pick)
    return tree


class _Aliases:
    """Объявление с другим именем: `kills: game["%player%_kills"]` - дальше `kills` значит game["%player%_kills"].
    Вверху файла - для всего файла, в функции - для этой функции; параметр функции закрывает имя файла."""

    def __init__(self, filename):
        self.filename = filename
        self.stack: list[dict] = []

    @staticmethod
    def alias_of(s):
        """AnnAssign `имя: game["настоящее имя"]` -> выражение game[...] или None."""
        a = getattr(s, "annotation", None)
        if isinstance(s, ast.AnnAssign) and isinstance(s.target, ast.Name) and isinstance(a, ast.Subscript) \
                and isinstance(a.value, ast.Name) and a.value.id in SCOPES \
                and (isinstance(a.slice, ast.JoinedStr)
                     or isinstance(a.slice, ast.Constant) and isinstance(a.slice.value, str)):
            return a
        return None

    def collect(self, body: list, into: dict, top=False) -> list:
        """Убрать объявления-псевдонимы из body (и вложенных блоков, кроме def), записать в into."""
        out = []
        for st in body:
            a = self.alias_of(st)
            if a is not None:
                into[st.target.id] = a
                if st.value is not None:  # x: game["имя"] = 5
                    out.append(ast.copy_location(ast.Assign(targets=[ast.Name(st.target.id, ast.Store())],
                                                            value=st.value), st))
                continue
            if not top and not isinstance(st, (ast.FunctionDef, ast.ClassDef)):
                for f in ("body", "orelse", "finalbody"):
                    sub = getattr(st, f, None)
                    if isinstance(sub, list) and sub:
                        setattr(st, f, self.collect(sub, into) or [ast.copy_location(ast.Pass(), st)])
            out.append(st)
        return out

    def run(self, tree, source="", imported=None):
        """imported - псевдонимы, полученные импортом из другого файла проекта."""
        self.lines = lines_of(source)
        aliases: dict = dict(imported or {})
        tree.body = self.collect(tree.body, aliases, top=True)
        for st in tree.body:  # короткое имя не должно совпадать с функцией, классом или постоянной
            names = [st.name] if isinstance(st, (ast.FunctionDef, ast.ClassDef)) else \
                [t.id for t in getattr(st, "targets", []) if isinstance(t, ast.Name) and hasattr(st, "_const")] or \
                ([st.target.id] if isinstance(st, ast.AnnAssign) and isinstance(st.target, ast.Name) else [])
            for nm in names:
                if nm in aliases:
                    raise CompileError(f"{nm}: имя уже объявлено как переменная {ast.unparse(aliases[nm])}", st,
                                       self.filename)
        self.stack = [aliases]
        for st in tree.body:
            if isinstance(st, ast.FunctionDef):
                self.visit_FunctionDef(st)
            elif isinstance(st, ast.ClassDef):
                for m in st.body:
                    if isinstance(m, ast.FunctionDef):
                        self.visit_FunctionDef(m)
            elif aliases:
                self.subst(st, aliases)
        tree.jmcpy_aliases = aliases
        return tree

    def subst(self, node, active):
        if isinstance(node, ast.stmt) and self.lines:  # из сотен имён файла - только те, что есть в тексте узла
            top = min([node.lineno, *(d.lineno for d in getattr(node, "decorator_list", ()))])
            words = set(_WORD.findall("".join(self.lines[top - 1:node.end_lineno])))
            active = {k: v for k, v in active.items() if k in words}
        if not active:
            return

        def pick(n):
            a = active.get(n.id) if isinstance(n, ast.Name) else None
            if a is None:
                return None
            new = _clone_at(a, n)
            new.ctx = n.ctx
            return new
        if isinstance(node, ast.stmt) and self.lines:
            rx = re.compile(r"\b(?:" + "|".join(map(re.escape, active)) + r")\b")
            _replace_where([node], self.lines, rx, pick)
        else:
            _replace_in(node, pick)

    def visit_FunctionDef(self, n):
        if any(isinstance(d, ast.Name) and d.id == "compile_time" for d in n.decorator_list):
            return n  # обычный Python при сборке: имена в нём - имена Python
        own: dict = {}
        n.body = self.collect(n.body, own) or [ast.copy_location(ast.Pass(), n)]
        if not own and not self.stack[-1]:
            return n
        params = {a.arg for a in n.args.posonlyargs + n.args.args + n.args.kwonlyargs}
        clash = params & set(own)
        if clash:
            raise CompileError(f"{next(iter(clash))}: имя параметра нельзя объявить другой переменной", n,
                               self.filename)
        redecl = {st.target.id for st in walk(n) if isinstance(st, ast.AnnAssign)
                  and isinstance(st.target, ast.Name) and self.alias_of(st) is None
                  and (isinstance(st.annotation, ast.Name) and st.annotation.id in SCOPES
                       or isinstance(st.annotation, ast.Subscript) and isinstance(st.annotation.value, ast.Name)
                       and st.annotation.value.id in SCOPES)}  # x: local в функции закрывает имя файла
        active = {k: v for k, v in self.stack[-1].items() if k not in params and k not in redecl}
        active.update(own)
        for d in n.args.defaults + [d for d in n.args.kw_defaults if d is not None]:  # в области файла
            self.subst(d, self.stack[-1])
        if active:
            for st in n.body:
                self.subst(st, active)
        return n


_SIGS: dict = {}


def _sets_own(op) -> bool:
    """Операция с переменными, первой меняет переменную с ником в имени."""
    vals = op.get("values") or []
    v = vals[0].get("value") if vals and op["action"].startswith("set_variable") else None
    return isinstance(v, dict) and "%player%" in str(v.get("variable")) \
        or any(_sets_own(x) for x in op.get("operations") or [])


def _dsl_sig(name):
    """Сигнатура конструктора значения из dsl (с кэшем) или None, если это не функция."""
    if name not in _SIGS:
        cls = getattr(dsl, name, None)
        try:
            init = inspect.signature(cls).parameters.get("_init")
            _SIGS[name] = inspect.signature(init.default if init is not None else cls)
        except (TypeError, ValueError):  # number = Union[...] и т.п.
            _SIGS[name] = None
    return _SIGS[name]


def _changes_fields(fn) -> bool:
    """Метод присваивает полям self."""
    me = fn.args.args[0].arg
    for x in walk(fn):
        if isinstance(x, (ast.Attribute, ast.Subscript)) and isinstance(x.ctx, ast.Store):
            while isinstance(x, (ast.Attribute, ast.Subscript)):
                x = x.value
            if isinstance(x, ast.Name) and x.id == me:
                return True
    return False


def _returns_value(body) -> bool:
    """Есть `return значение` (обход только инструкций: выражения не нужны)."""
    for st in body:
        if isinstance(st, ast.Return):
            if st.value is not None:
                return True
            continue
        for f in ("body", "orelse", "finalbody"):
            sub = getattr(st, f, None)
            if isinstance(sub, list) and _returns_value(sub):
                return True
        for h in getattr(st, "handlers", None) or getattr(st, "cases", None) or ():
            if _returns_value(h.body):
                return True
    return False


class _Objectify(ast.NodeTransformer):
    """p.x -> p["x"], p.m(a) -> "Класс.m"(p, a), l.append_value(5) -> variable.append_value(l, 5)."""

    def __init__(self, comp):
        self.comp = comp

    def visit_Call(self, n):
        f = n.func
        if isinstance(f, ast.Attribute):
            cls = self.comp.type_of(f.value)
            if cls is not None:
                r = self.comp.find_method(cls, f.attr)
                if r is None:
                    raise self.comp.err(f"у {cls} нет метода {f.attr}", n)
                if self.comp.is_const_name(f.value) and self.comp.mutates(cls, f.attr):
                    self.comp.warn(f"{ast.unparse(f)}(): метод меняет поля копии, постоянная останется прежней; "
                                   f"нужен свой объект - x = {ast.unparse(f.value)}", n)
                n.args = [self.visit(a) for a in n.args]
                n.keywords = [self.visit(k) for k in n.keywords]
                args = n.args if r[1] else [f.value] + n.args
                return ast.Call(func=ast.Name(id=r[0], ctx=ast.Load()), args=args, keywords=n.keywords,
                                lineno=n.lineno, col_offset=n.col_offset)
            m = self.comp.var_method(f)
            if m is not None:
                n.args = [self.visit(a) for a in n.args]
                n.keywords = [self.visit(k) for k in n.keywords]
                ins = [a for a in m.args if a.id not in m.returns]
                rest = n.args
                if not ins:  # m.clear_map()
                    if rest or n.keywords:
                        raise self.comp.err(f"{f.attr}(): без аргументов", n)
                    call = ast.copy_location(ast.Call(func=ast.Attribute(
                        value=ast.Name(id="variable", ctx=ast.Load()), attr=f.attr, ctx=ast.Load()),
                        args=[], keywords=[]), n)
                    call._self = f.value
                    return call
                if ins[0].plural:  # s.set_item_lore(["a", "b"]): сам предмет - не первый вход
                    if any(isinstance(a, ast.Starred) for a in rest):
                        raise self.comp.err(f"{f.attr}(*...): не поддерживается", n)
                    if rest and not (len(rest) == 1 and isinstance(rest[0], (ast.List, ast.Name))):
                        rest = [ast.copy_location(ast.List(elts=rest, ctx=ast.Load()), n)]
                    kws = [ast.keyword(arg=ins[0].id, value=x) for x in rest] + n.keywords
                    call = ast.Call(func=ast.Attribute(value=ast.Name(id="variable", ctx=ast.Load()), attr=f.attr,
                                                       ctx=ast.Load()), args=[],
                                    keywords=[ast.keyword(arg="item", value=f.value)] + kws,
                                    lineno=n.lineno, col_offset=n.col_offset)
                    call._self = f.value
                    return call
                named = {k.arg for k in n.keywords}
                if len(rest) > 1 and any(a.plural and a.id not in named for a in ins[2:]):
                    # s.set_item_custom_tag("имя", "значение"): два списка - по одному значению в каждый
                    rest = [ast.List(elts=[x], ctx=ast.Load()) if i < len(ins) - 1 and ins[i + 1].plural
                            and not isinstance(x, (ast.List, ast.Starred)) else x for i, x in enumerate(rest)]
                elif len(ins) > 1 and ins[1].plural and rest and not any(
                        isinstance(a, ast.Starred) for a in rest):
                    rest = [ast.List(elts=rest, ctx=ast.Load())]  # l.append_value(5, 6)
                call = ast.Call(func=ast.Attribute(value=ast.Name(id="variable", ctx=ast.Load()), attr=f.attr,
                                                   ctx=ast.Load()),
                                args=[f.value] + rest, keywords=n.keywords,
                                lineno=n.lineno, col_offset=n.col_offset)
                call._self = f.value if m.returns else None  # с результатом: в саму переменную
                return call
            if isinstance(f.value, ast.Name) and f.value.id in self.comp.classes:
                r = self.comp.find_method(f.value.id, f.attr)
                if r is None:
                    raise self.comp.err(f"у {f.value.id} нет метода {f.attr}", n)
                self.generic_visit(n)
                return ast.Call(func=ast.Name(id=r[0], ctx=ast.Load()), args=n.args, keywords=n.keywords,
                                lineno=n.lineno, col_offset=n.col_offset)
        return self.generic_visit(n)

    def visit_Attribute(self, n):
        cls = self.comp.type_of(n.value)
        if cls is not None:
            if n.attr not in self.comp.class_fields(cls):
                if n.attr == "name" and self.comp.is_const_name(n.value) and "." in n.value.id:
                    return ast.copy_location(ast.Constant(n.value.id.split(".")[1]), n)
                if n.attr == "value" and self.comp.is_const_name(n.value):
                    return n.value
                raise self.comp.err(f"у {cls} нет поля {n.attr}", n)
            return ast.Subscript(value=n.value, slice=ast.Constant(n.attr), ctx=n.ctx,
                                 lineno=n.lineno, col_offset=n.col_offset)
        if self.comp.is_const_name(n.value) and "." in n.value.id and n.attr in ("name", "value"):
            return ast.copy_location(ast.Constant(n.value.id.split(".")[1]), n) if n.attr == "name" else n.value
        return self.generic_visit(n)


class ClassInfo:
    """Класс: поля (имя -> значение по умолчанию или None) и методы (имя -> функция "Класс.метод")."""

    def __init__(self, name, bases):
        self.name = name
        self.bases = bases
        self.fields: dict[str, ast.AST | None] = {}
        self.methods: dict[str, str] = {}
        self.static: set[str] = set()
        self.init = None                        # __init__ (InlineFn): поля, известные при сборке
        self.mutating: set[str] = set()         # методы, которые меняют поля self


def jdump(o) -> str:
    return json.dumps(o, ensure_ascii=False, separators=(",", ":"))


def text(s, parsing):
    return {"type": "text", "text": s, "parsing": parsing}


class Compiler(InlineMixin):
    def __init__(self, source: str, filename="<jmcpy>", compile_time=False):
        self.m = meta()
        self.compile_time = comptime.allowed(compile_time)  # выполнять ли Python при сборке
        self.src = source
        self.src_lines = lines_of(source)
        self.filename = filename
        tree = constants(ast.parse(source, filename), self.err)
        self.tree = _Aliases(filename).run(_scope_attrs(tree, source), source)
        self.file_aliases = self.tree.jmcpy_aliases
        self.parsing = "plain"
        self.decl: dict[str, str] = {}
        self.local_decl: dict[str, str] = {}
        self.params: set[str] = set()
        self.funcs: dict[str, str] = {}  # имя def -> имя функции JustMC
        self.procs: dict[str, str] = {}
        self.warnings: list[str] = []
        self.pre: list = []          # операции, которые нужно выполнить до текущей инструкции
        self.lazy_chain = {}         # временная -> член цепочки сравнений, который считается при первом сравнении
        self.calls = 0               # сколько вызовов функций-со-значением в текущей инструкции
        self.ntmp = 0
        self.stored: set[str] = set()  # PI и E, которым обработчик присваивает значение
        self.as_is = False  # внутри list(...) и map(...)
        self.var_params: set[str] = set()
        self.returning: set[str] = set()       # def, у которых есть return значение
        self.fn_params: dict[str, list] = {}   # def -> имена параметров по порядку
        self.fn_required: dict[str, list] = {}  # def -> обязательные параметры
        self.fn_pynames: dict[str, list] = {}   # def -> имена параметров в Python
        self.consts: dict[str, ast.AST] = {}   # ИМЯ = значение вверху файла
        self.cur_kind = self.cur_name = None
        self.default_select = None             # with target.x:
        self.classes: dict[str, ClassInfo] = {}  # классы (словарь + функции "Класс.метод")
        self.fn_returns: dict[str, str] = {}   # функция -> класс результата (-> Класс)
        self.obj_types: dict[str, str] = {}    # переменная -> класс в текущей строке
        self.global_obj: dict[str, str] = {}   # x: game[Класс] вверху файла
        self.var_types: dict[str, str] = {}    # x: game[number] вверху файла
        self.hints: dict[str, str] = {}        # вид локальных переменных без строгого типа: map или array
        self.uses_methods = pymethods.USED.search(source) is not None
        self.local_types: dict[str, str] = {}  # x: number = 5 в обработчике
        self.cur_ret: str | None = None        # def f() -> number
        self.fn_ptypes: dict[str, list] = {}   # def -> типы параметров (None - любой)
        self.used_names: set[str] = set()      # имена переменных обработчика
        self.errors: list[CompileError] = []   # ошибки в инструкциях: сборка идёт дальше и называет все
        self.init_inline()

    def err(self, msg, node=None):
        return CompileError(msg, node, self.filename)

    def warn(self, msg, node=None):
        line = getattr(node, "lineno", "?")
        msg = f"{self.filename}:{line}: {msg}"
        if msg not in self.warnings[-20:]:  # выражение может разбираться дважды
            self.warnings.append(msg)

    # ---------- литералы ----------

    def literal(self, node):
        try:
            return ast.literal_eval(node)
        except (ValueError, TypeError, SyntaxError):
            raise self.err("ожидалось постоянное значение", node)

    def const_str(self, node, what="строка"):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            return node.value
        raise self.err(f"ожидалась {what}", node)

    def str_value(self, node, what="строка"):
        """Строка или f-строка (плейсхолдеры через {...}) -> текст для сервера."""
        if isinstance(node, ast.JoinedStr):
            return self.fstring(node)
        c = self.const_value(node) if self.is_const_name(node) else None  # game[NAME]
        return c if isinstance(c, str) else self.const_str(node, what)

    def number_lit(self, node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            if isinstance(node.value, float) and not math.isfinite(node.value):
                raise self.err("число слишком большое", node)
            return node.value
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            v = self.number_lit(node.operand)
            return -v if isinstance(node.op, ast.USub) else v
        raise self.err("ожидалось число", node)

    def ctor_number(self, name, node):
        """Число внутри sound(...), item(...) и подобных; для переменной - подсказка, чем её задать."""
        try:
            return self.number_lit(node)
        except CompileError:
            hint = NUMBER_HINTS.get(name)
            if hint is None or self.const_value(node) is not None:
                raise
            raise self.err(f"{name}(...): здесь нужно готовое число, а не {ast.unparse(node)}; "
                           f"переменную задаёт {hint}", node) from None

    def as_json(self, v, node) -> str:
        try:
            return json.dumps(v, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
        except (TypeError, ValueError):
            raise self.err("значение не записать в JSON: нужны числа, строки, списки и словари", node) from None

    def call_kwargs(self, node: ast.Call) -> dict:
        out = {}
        for k in node.keywords:
            if k.arg is None:
                if not isinstance(k.value, ast.Dict):
                    raise self.err("**аргументы: нужен словарь-литерал", k.value)
                for kk, vv in zip(k.value.keys, k.value.values):
                    out[self.const_str(kk, "строка-имя аргумента")] = vv
            else:
                if k.arg in out:  # lore.set_item_lore(item=x): item - уже сама переменная перед точкой
                    raise self.err(f"аргумент {k.arg} задан дважды: он уже указан перед точкой", k.value)
                out[k.arg] = k.value
        return out

    # ---------- переменные ----------

    def scope_of(self, name):
        if name in self.params:
            return "line"
        if name in self.local_decl:
            return self.local_decl[name]
        return self.decl.get(name, "line")

    def variable(self, node):
        """Переменная (Name или scope["имя"]) или None."""
        if isinstance(node, ast.Name):
            return {"type": "variable", "variable": node.id, "scope": self.scope_of(node.id)}
        if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name) and node.value.id in SCOPES:
            return {"type": "variable", "variable": self.str_value(node.slice, "строка-имя переменной"),
                    "scope": node.value.id}
        return None

    def target(self, node, top=True):
        if isinstance(node, ast.Name) and node.id == "_":
            return {}
        if self.is_const_name(node):
            raise self.err(f"{node.id} - постоянная, ей нельзя присваивать", node)
        if top and isinstance(node, ast.List):
            return {"type": "array", "values": [self.target(x, False) for x in node.elts]}
        v = self.variable(node)
        if v is None:
            raise self.err("ожидалась переменная", node)
        return v

    # ---------- типы переменных ----------

    @staticmethod
    def type_name(ann):
        """number / text / ... (и int, float, str, list, dict) -> тип или None."""
        if isinstance(ann, ast.Name):
            t = TYPE_ALIASES.get(ann.id, ann.id)
            if t in VAR_TYPES:
                return t
        return None

    def global_ref(self, name) -> bool:
        """name в обработчике - та же переменная, что объявлена вверху файла (не параметр, не своя область)."""
        return name in self.decl and name not in self.params \
            and self.local_decl.get(name, self.decl[name]) == self.decl[name]

    def declare_type(self, name, t, node, table=None):
        table = self.local_types if table is None else table
        old = table.get(name)
        if old is None and table is self.local_types and self.global_ref(name):
            old = self.var_types.get(name)
        if old is not None and old != t:
            raise self.err(f"{name} уже объявлена как {old}, а не {t}", node)
        table[name] = t

    def key_name(self, node):
        """Имя переменной для проверки типа: x или game["x"] (если x объявлена в этой области)."""
        if isinstance(node, ast.Name):
            if node.id in SCOPES or node.id == "_" or self.is_const_name(node):
                return None
            return node.id
        if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name) and node.value.id in SCOPES \
                and isinstance(node.slice, ast.Constant) and isinstance(node.slice.value, str):
            k = node.slice.value
            if self.local_decl.get(k, self.decl.get(k, "line")) == node.value.id:
                return k
        return None

    def var_type(self, name):
        if name is None:
            return None
        if name in self.local_types:
            return self.local_types[name]
        if self.global_ref(name):
            return self.var_types.get(name)
        return None

    def expr_type(self, n):
        """Тип значения, если он известен при сборке, иначе None."""
        c = self.const_value(n)
        if c is not None:
            if isinstance(c, bool):
                return None
            return "number" if isinstance(c, (int, float)) else "text"
        if isinstance(n, ast.JoinedStr):
            return "text"
        if isinstance(n, ast.List):
            return "array"
        if isinstance(n, ast.Dict):
            return "map"
        if self.is_const_name(n):
            return self.expr_type(self.consts[n.id])
        if isinstance(n, ast.Subscript) and self.const_root(n) is not None:
            v = self.static(n)
            return None if v is None else self.expr_type(v)
        if isinstance(n, (ast.Name, ast.Subscript)):
            t = self.var_type(self.key_name(n))
            if t is None and isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Constant) \
                    and isinstance(n.value, ast.Name):
                t = self.scope_types.get((n.value.id, n.slice.value))
            return t if t is None or t in VAR_TYPES else None
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
            f = n.func.id
            if f in CTOR_TYPES and f not in self.funcs:
                return CTOR_TYPES[f]
            r = self.fn_returns.get(f)
            if r is not None:
                return self.type_name(ast.Name(id=r))
            return None
        if isinstance(n, (ast.BinOp, ast.UnaryOp)) and self.numeric_expr(n):
            return "number"
        if isinstance(n, ast.IfExp):
            a, b = self.expr_type(n.body), self.expr_type(n.orelse)
            return a if a == b else None
        return None

    def check_type(self, want, node, what):
        """Значение node должно быть типа want (если тип значения известен)."""
        if want in (None, "any"):
            return
        got = self.expr_type(node)
        if got is not None and got != "any" and got != want:
            raise self.err(f"{what}: нужен {want}, а значение - {got}", node)

    def check_var(self, want, node, what):
        """Объявленная переменная другого типа в вход want (литералы не проверяются)."""
        if want in (None, "any") or not isinstance(node, (ast.Name, ast.Subscript)):
            return
        t = self.var_type(self.key_name(node))
        if t is not None and t != "any" and t != want:
            raise self.err(f"{what}: нужен {want}, а {ast.unparse(node)} - {t}", node)

    # ---------- значения ----------

    def side(self, t, x, node):
        """t = x как отдельная ветка: её подготовка (вызовы и т.п.) остаётся внутри ветки."""
        saved, self.pre = self.pre, []
        try:
            ops = self.assign(t, x, node)
            return self.pre + ops
        finally:
            self.pre = saved

    def needs_branch(self, node) -> bool:
        """В выражении есть то, чего нет в формуле: условие-действие, in / not in, цепочка сравнений."""
        for x in walk(node):
            if isinstance(x, ast.Compare) and (len(x.ops) > 1 or any(isinstance(o, (ast.In, ast.NotIn))
                                                                    for o in x.ops)):
                return True
            if isinstance(x, ast.Call) and isinstance(x.func, ast.Attribute):
                act = self.resolve_action(x)
                if act is not None and act.is_condition:
                    return True
        return False

    def bool_value(self, node) -> bool:
        """Значение-условие, которое считается через if в 1/0 (а не формулой)."""
        if isinstance(node, ast.BoolOp):
            return self.has_calls(node) or self.needs_branch(node) or not self.numeric_expr(node)
        if isinstance(node, ast.Compare) or (isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not)):
            return self.needs_branch(node) or not self.numeric_expr(node)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            act = self.resolve_action(node)
            return act is not None and act.is_condition
        return False

    def lazy_temp(self, e):
        """and/or и тернарный с вызовами внутри формулы или f-строки: сначала во временную (лениво)."""
        if (isinstance(e, ast.IfExp) and (self.has_calls(e) or self.needs_branch(e.test))) or self.bool_value(e):
            t = self.value(e)
            self.params.add(t["variable"])
            return ast.copy_location(ast.Name(id=t["variable"], ctx=ast.Load()), e)
        return e

    def fold_const(self, e):
        """L[0], D["a"], len(L) от постоянных - готовое значение (в f-строках, формулах и значениях)."""
        e = self.fold_item(e)
        if isinstance(e, (ast.IfExp, ast.BoolOp, ast.Compare)) or isinstance(e, ast.UnaryOp) and isinstance(e.op, ast.Not):
            return self.fold_test(e)
        if isinstance(e, ast.Call) and isinstance(e.func, ast.Name) and e.func.id == "len" and len(e.args) == 1 \
                and not e.keywords and e.func.id not in self.funcs:
            x = self.fold_item(e.args[0])
            if self.is_const_name(x):
                x = self.consts[x.id]
            if isinstance(x, (ast.List, ast.Dict)) and not any(isinstance(y, ast.Starred) for y in getattr(x, "elts", [])) \
                    and None not in getattr(x, "keys", []):
                return ast.copy_location(ast.Constant(len(x.elts if isinstance(x, ast.List) else x.keys)), e)
            if isinstance(x, ast.Constant) and isinstance(x.value, str) and "%" not in x.value:
                return ast.copy_location(ast.Constant(len(x.value)), e)
        return e

    def fold_test(self, e):
        """1 if DEBUG else 2, DEBUG and x - известная при сборке часть. Без постоянных - как написано."""
        test = e.test if isinstance(e, ast.IfExp) else e
        if not any(self.is_const_name(x) or getattr(x, "_known", False) for x in walk(test)):
            return e
        x = self.fold_bool(test)
        c = self.const_value(x)
        if isinstance(e, ast.IfExp):
            return e if c is None else self.fold_const(e.body if c else e.orelse)
        if c is not None:
            return ast.copy_location(ast.Constant(int(bool(c))), e)
        if x is e or isinstance(x, (ast.Compare, ast.BoolOp)) or isinstance(x, ast.UnaryOp) and isinstance(x.op, ast.Not):
            return x
        return ast.copy_location(ast.Compare(left=x, ops=[ast.NotEq()], comparators=[ast.copy_location(
            ast.Constant(0), e)]), e)  # DEBUG and y - это 1 или 0, а не y

    def fold_item(self, node, depth=0):
        """SPAWNS[0] от постоянного списка/словаря с постоянным индексом -> сам элемент (при сборке)."""
        if depth > 50 or not isinstance(node, ast.Subscript) or not isinstance(node.value, (ast.Name, ast.Subscript)):
            return node
        base = node.value
        if isinstance(base, ast.Subscript):
            base = self.fold_item(base, depth + 1)
        elif self.is_const_name(base):
            base = self.consts[base.id]
        else:
            return node
        k = self.const_value(node.slice)
        if isinstance(base, ast.List) and isinstance(k, int) and not isinstance(k, bool) \
                and -len(base.elts) <= k < len(base.elts) and not any(isinstance(x, ast.Starred) for x in base.elts):
            return base.elts[k]  # L[-1] - последний, как в Python
        if isinstance(base, ast.Dict) and isinstance(k, (str, int, float)) and not isinstance(k, bool) \
                and None not in base.keys:
            for kk, vv in reversed(list(zip(base.keys, base.values))):  # как в Python: последний ключ
                if self.const_value(kk) == k:
                    return vv
        return node

    def value(self, node, arg: Arg | None = None, elem=False):
        node = self.fold_const(node)
        if isinstance(node, ast.Name) or (isinstance(node, (ast.BinOp, ast.UnaryOp)) and any(
                isinstance(x, ast.Name) for x in walk(node))):
            # S = "a" + "b", Y = X * 2, -X -> готовое значение; 180 / 3.14 без имён остаётся формулой (как в мире)
            c = self.const_value(node)
            if c is not None and not isinstance(c, bool):
                node = ast.copy_location(ast.Constant(c), node)
        elif isinstance(node, ast.BinOp):
            c = self.const_value(node)
            if isinstance(c, str):  # "a" + "b" - строка (формулой текст не сложить)
                node = ast.copy_location(ast.Constant(c), node)
        if arg is not None and arg.type in STRICT_ARGS and (elem or not arg.plural):
            self.check_var(arg.type, node, arg.id)
        if isinstance(node, ast.Constant):
            v = node.value
            if v is None:
                return {}
            if isinstance(v, bool):  # в вариантах - TRUE и FALSE, в остальных местах - 1 и 0
                if arg is not None and arg.type == "enum" and {"TRUE", "FALSE"} <= set(arg.enum or ()):
                    return {"type": "enum", "enum": "TRUE" if v else "FALSE"}
                if arg is not None and arg.type == "enum":
                    raise self.err(f"{arg.id}: здесь варианты {', '.join(arg.enum or ())}", node)
                return {"type": "number", "number": int(v)}
            if isinstance(v, (int, float)):
                return {"type": "number", "number": self.number_lit(node)}
            if isinstance(v, str):
                if arg is not None and arg.type == "enum":
                    self.check_enum(arg, v, node)
                    return {"type": "enum", "enum": v}
                return text(v, self.parsing)
            raise self.err(f"неподдерживаемое значение {v!r}", node)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)) \
                and isinstance(node.operand, ast.Constant):
            return {"type": "number", "number": self.number_lit(node)}
        if self.is_const_name(node):
            return self.value(self.consts[node.id], arg, elem)
        if self.is_inline(node):
            return self.inline_value(node)
        if self.is_fn_value(node):
            return self.call_value(node)
        if self.ctor_class(node) is not None:
            t = self.tmp()
            self.pre.extend(self.construct(self.ctor_class(node), node, t))
            return t
        if self.is_item(node):
            t = self.tmp()
            self.pre.append(self.get_item(node, t))
            return t
        if self.bool_value(node):  # a and f(), x in l, 0 < a < 5, player.is_sneaking(): 1/0 через условие
            t = self.tmp()
            self.pre.extend(self.branch(node, [self.set_num(t, 1)], [self.set_num(t, 0)]))
            return t
        if isinstance(node, ast.IfExp) and (not self.numeric_expr(node) or self.has_calls(node)
                                            or self.needs_branch(node.test)):
            t = self.tmp()
            self.pre.extend(self.branch(node.test, self.side(t, node.body, node), self.side(t, node.orelse, node)))
            return t
        if isinstance(node, ast.JoinedStr):
            if arg is not None and arg.type == "enum":
                return {"type": "enum", "enum": self.fstring(node)}
            return text(self.fstring(node), self.parsing)
        if self.is_formula(node):
            return {"type": "number", "number": self.formula_text(node)}
        var = self.variable(node)
        if var is not None:
            if isinstance(node, ast.Name) and node.id == "_":  # пропуск; у предметов пустой слот - это air
                return {"type": "item", "item": nbt.EMPTY_ITEM} if arg is not None and arg.type == "item" else {}
            return var
        if isinstance(node, ast.List):
            eltarg = arg if (arg is not None and arg.plural and not elem) else None
            out = {"type": "array", "values": [self.value(x, eltarg, True) for x in node.elts]}
            return out if eltarg is not None else self.computed(out)
        if isinstance(node, ast.Dict):
            vals = {}
            for k, x in zip(node.keys, node.values):
                if k is None:
                    raise self.err("** в словаре не поддерживается", x)
                vals[jdump(self.value(k))] = self.value(x)
            out = {"type": "map", "values": vals}
            return out if arg is not None and arg.id == "args" else self.computed(out)  # аргументы функции
        if isinstance(node, ast.Call):
            made = self.computed_ctor(node)
            if made is not None and isinstance(made.func, ast.Attribute):
                t = self.tmp()
                self.pre.extend(self.assign(t, made, node))
                return t
            return self.ctor(self.static_args(made or node), arg)
        e = self.enum_const(node)
        if e is not None:
            if arg is not None and arg.type == "enum":
                self.check_enum(arg, e, node)
            return {"type": "enum", "enum": e}
        raise self.err(f"не значение: {ast.unparse(node)}", node)

    def computed(self, v):
        """Список или словарь с переменными внутри - сначала во временную переменную (см. literals)."""
        if self.as_is or not dynamic(v):
            return v
        t = self.tmp()
        self.pre.extend(self.build(t, v))
        return t

    def build(self, into, v) -> list:
        """into = [..] или {..}."""
        def op(aid, *vals):
            return self.make_op(aid, [{"name": "variable", "value": into}] + [
                {"name": k, "value": x} for k, x in vals], None)

        def arr(xs):
            return {"type": "array", "values": xs}

        if v["type"] == "array":
            cells = list(v["values"])
            while cells and cells[-1] == {}:
                cells.pop()
            keys = []
            same = builds_list(cells)
        else:
            keys, cells = [json.loads(k) for k in v["values"]], list(v["values"].values())
            same = builds_map(keys, cells) and {} not in keys
        if not same:
            return [op("set_variable_value", ("value", v))]
        if mentions(keys + cells, str(into.get("variable"))):  # x = [x, 1]
            t = self.tmp()
            return self.build(t, v) + [op("set_variable_value", ("value", t))]
        if v["type"] == "array":
            if not cells:
                return [op(CREATE_LIST)]
            n, out = room(CREATE_LIST, "values"), []
            while cells:
                k = min(n, len(cells))
                while k and cells[k - 1] == {}:  # пустой хвост действия не учитывается: пропуск - в следующее
                    k -= 1
                if not k:
                    raise self.err(f"в списке больше {n} пропусков подряд")
                out.append(op("set_variable_append_value" if out else CREATE_LIST, ("values", arr(cells[:k]))))
                cells = cells[k:]
            return out
        if not keys:
            return [op(CREATE_MAP)]
        n = room(MAP_FROM, "keys")
        return [op(MAP_FROM, ("keys", arr(keys[:n])), ("values", arr(cells[:n])))] + [
            op("set_variable_set_map_value", ("map", into), ("key", arr([k])), ("value", arr([x])))
            for k, x in zip(keys[n:], cells[n:])]

    def literal_value(self, node, arg=None):
        """Значение как есть: переменные внутри списка не вычисляются."""
        was, self.as_is = self.as_is, True
        try:
            return self.value(node, arg)
        finally:
            self.as_is = was

    def check_enum(self, arg, e, node):
        """Неизвестный вариант - предупреждение, а не ошибка: на сервере он может быть новее данных."""
        if not arg.enum or e in arg.enum or "%" in e:
            return
        near = difflib.get_close_matches(e.upper(), arg.enum, 3, 0.5)
        hint = "возможно, " if near else "есть "
        names = ", ".join(repr(x) for x in near or list(arg.enum)[:8]) + ("" if near or len(arg.enum) <= 8 else " и другие")
        self.warn(f"{arg.id}: неизвестный вариант {e!r}; {hint}{names}", node)

    def enum_const(self, node):
        """enums.merging.SPACES -> "SPACES"."""
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Attribute) \
                and isinstance(node.value.value, ast.Name) and node.value.value.id == "enums":
            vals = self.m.enums.get(node.value.attr)
            if vals is None or node.attr not in vals:
                raise self.err(f"нет варианта enums.{node.value.attr}.{node.attr}", node)
            return node.attr
        return None

    def computed_ctor(self, node):
        """location(x, 64, z) с переменными -> variable.set_all_coordinates(...), иначе None.
        Выражение из постоянных - готовое число: location(0.5 + R, 64, 0)."""
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in COMPUTED) \
                or node.func.id in self.funcs:
            return None
        name = node.func.id
        first, kw = self.bind_dsl(name, node)
        if first:
            kw = {"x": first[0], **kw}
        fixed = {}
        for k, v in kw.items():
            c = self.const_value(v)
            if isinstance(c, (int, float)) and not isinstance(c, bool):
                fixed[k] = ast.copy_location(ast.Constant(c), v)
            elif c is not None or isinstance(v, ast.Constant) or self.expr_type(v) not in (None, "any", "number"):
                raise self.err(f"{name}(...): {k} - нужно число", v)
        kws = [ast.keyword(arg=k, value=fixed[k] if len(fixed) == len(kw) else v) for k, v in kw.items()]
        if len(fixed) == len(kw):
            return ast.copy_location(ast.Call(func=node.func, args=[], keywords=kws), node)
        if self.as_is:
            raise self.err(f"{name}(...): здесь нужны готовые числа, а не переменные", node)
        f = ast.Attribute(value=ast.Name(id="variable", ctx=ast.Load()), attr=COMPUTED[name], ctx=ast.Load())
        return ast.fix_missing_locations(ast.copy_location(ast.Call(func=f, args=[], keywords=kws), node))

    def bind_dsl(self, name, node):
        """Аргументы конструктора значения по сигнатуре из dsl: лишние и неизвестные - ошибка;
        -> ([первый позиционный], {имя: узел} для остальных)."""
        a, kw = list(node.args), self.call_kwargs(node)
        if any(isinstance(x, ast.Starred) for x in a):
            raise self.err(f"{name}(*...): не поддерживается", node)
        sig = _dsl_sig(name)
        if sig is None:
            return a, kw
        params = [p for p in sig.parameters if p != "self"]
        try:
            sig.bind(*([None] if "self" in sig.parameters else []), *a, **kw)
        except TypeError as e:
            raise self.err(f"{name}(...): {sig_error(e)}", node)
        if params and params[0] in kw and not a:  # raw(json={...}) - как raw({...})
            a = [kw.pop(params[0])]
        for i in range(1, len(a)):  # location(1, 2, 3) -> y=, z= по именам
            kw[params[i]] = a[i]
        return a[:1], kw

    def ctor(self, node: ast.Call, arg):
        f = node.func
        gid = self.game_value_id(f)
        if gid is not None:
            if node.args:
                raise self.err("у игрового значения только select=", node)
            kw = self.call_kwargs(node)
            sel = DEFAULT_SELECTION if self.m.values[gid].get("selector") is not None else "null"
            for k, v in kw.items():
                if k != "select":
                    raise self.err(f"неизвестный аргумент {k}", v)
                s = self.sel(v)
                sel = "null" if s is None else jdump({"type": s})
            return {"type": "game_value", "game_value": gid, "selection": sel}
        if not isinstance(f, ast.Name):
            raise self.err(f"не значение: {ast.unparse(node)}", node)
        name = f.id
        if name == "value":  # сырой вид: value("id", select=...)
            gid = self.const_str(node.args[0], "строка-id игрового значения") if node.args else None
            if gid is None:
                raise self.err('value("id", select=...)', node)
            sel = DEFAULT_SELECTION
            for k, v in self.call_kwargs(node).items():
                if k != "select":
                    raise self.err(f"неизвестный аргумент {k}", v)
                x = self.sel(v)
                sel = "null" if x is None else jdump({"type": x})
            return {"type": "game_value", "game_value": gid, "selection": sel}
        a, kw = self.bind_dsl(name, node)

        def num(n):
            return self.ctor_number(name, n)

        def opt(key, pos, conv):
            if key in kw:
                return conv(kw[key])
            if len(a) > pos:
                return conv(a[pos])
            return None

        if name == "text":
            s = self.str_value(a[0])
            p = opt("parsing", 1, self.const_str) or "plain"
            if p not in TEXT_PARSINGS:
                raise self.err(f"тип текста: {TEXT_PARSINGS}", node)
            return text(s, p)
        if name == "num":
            return {"type": "number", "number": self.str_value(a[0])}
        if name == "enum":
            out = {"type": "enum", "enum": self.const_str(a[0])}
            vn = opt("variable", 1, lambda n: n)
            if vn is not None:
                v = self.variable(vn)
                if v is None:
                    raise self.err("ожидалась переменная", vn)
                out["variable"], out["scope"] = v["variable"], v["scope"]
            return out
        if name == "location":
            out = {"type": "location"}
            for i, k in enumerate(("x", "y", "z")):
                out[k] = opt(k, i, num)
                if out[k] is None:
                    raise self.err(f"Location: нет {k}", node)
            out["yaw"] = opt("yaw", 3, num) or 0.0
            out["pitch"] = opt("pitch", 4, num) or 0.0
            return out
        if name == "vector":
            out = {"type": "vector"}
            for i, k in enumerate(("x", "y", "z")):
                out[k] = opt(k, i, num)
                if out[k] is None:
                    raise self.err(f"Vector: нет {k}", node)
            return out
        if name == "item":
            return {"type": "item", "item": self.item(node, a, kw)}
        if name == "block":
            return {"type": "block", "block": self.const_str(a[0])}
        if name == "sound":
            out = {"type": "sound", "sound": self.const_str(a[0])}
            vol = opt("volume", 1, num)
            pit = opt("pitch", 2, num)
            out["pitch"] = 1.0 if pit is None else pit
            out["volume"] = 1.0 if vol is None else vol
            out["variation"] = opt("variation", 3, self.const_str) or ""
            out["source"] = opt("source", 4, self.const_str) or "MASTER"
            return out
        if name == "potion":
            out = {"type": "potion", "potion": self.const_str(a[0])}
            out["amplifier"] = opt("amplifier", 1, num) or 0
            d = opt("duration", 2, num)
            out["duration"] = -1 if d is None else d  # без длительности - бесконечно
            return out
        if name == "particle":
            out = {"type": "particle", "particle_type": self.const_str(a[0])}
            for k, n in kw.items():
                out[k] = self.const_str(n) if k == "material" else num(n)
            return out
        if name == "cell":
            out = {"type": "cell", "cell": self.str_value(a[0])}
            if "global_" in kw and self.literal(kw["global_"]):
                out["global"] = "true"
            for k in ("storage", "storage_path"):
                if k in kw:
                    out[k] = self.str_value(kw[k])
            return out
        if name == "localized_text":
            if len(a) != 1 or kw:
                raise self.err("localized_text({...}) или localized_text(\"json\")", node)
            d = self.literal(a[0])
            if isinstance(d, dict):
                d = self.as_json(d, node)
            if not isinstance(d, str):
                raise self.err("localized_text: словарь или строка JSON", node)
            return {"type": "localized_text", "data": d}
        if name == "raw":
            o = self.literal(a[0])
            if not isinstance(o, dict):
                raise self.err("raw: нужен словарь", node)
            self.as_json(o, node)
            return o
        if name in ("list", "array", "map"):  # array - прежнее имя list
            want = ast.Dict if name == "map" else ast.List
            inner = a[0] if a else kw.get("values", ast.Dict(keys=[], values=[]) if name == "map"
                                          else ast.List(elts=[], ctx=ast.Load()))
            if not isinstance(inner, want) or len(a) > 2:
                raise self.err(f"{name}(литерал, name=...)", node)
            out = self.literal_value(inner, None if arg is not None and arg.type == "item" else arg)
            nm = kw.get("name", a[1] if len(a) > 1 else None)
            if nm is not None:
                out["custom_name"] = self.const_str(nm)
            return out
        raise self.err(f"неизвестная функция значения {name}()", node)

    def item(self, node, a, kw) -> str:
        """item("diamond_sword", count=3, name=..., components={...}) или item(b64="...") -> base64."""
        try:
            return self._item(node, a, kw)
        except CompileError:
            raise
        except (struct.error, OverflowError, TypeError, KeyError, ValueError) as e:
            raise self.err(f"item: значение не записать в NBT ({e})", node)

    def _item(self, node, a, kw) -> str:
        for k in ("b64", "snbt"):  # как хранит сервер: base64 или старая запись SNBT {Count:1b,id:"..."}
            if k in kw:
                if a or len(kw) != 1:
                    raise self.err(f"item({k}=...): только строка данных предмета", node)
                return self.const_str(kw[k])
        if len(a) != 1:
            raise self.err('item("id", count=..., name=..., components={...})', node)
        iid = self.const_str(a[0], "строка-id предмета")
        if iid in ("air", "minecraft:air") and not kw:
            return nbt.EMPTY_ITEM
        err = self.err
        comps = {}
        for k, x in kw.items():
            if k in ("count", "data_version", "components"):
                continue
            if k not in nbt.ITEM_SUGAR:
                raise self.err(f"item: неизвестный аргумент {k} (компоненты - в components={{...}})", x)
            if k == "name" and isinstance(x, (ast.Constant, ast.JoinedStr)):
                v = nbt.legacy_component(self.str_value(x))
            elif k == "lore":
                if not isinstance(x, ast.List) or not x.elts:
                    raise self.err("lore: непустой список строк или компонентов", x)
                v = nbt.TypedList(nbt.COMPOUND, [
                    nbt.legacy_component(self.str_value(e)) if isinstance(e, (ast.Constant, ast.JoinedStr))
                    else nbt.from_ast(e, err) for e in x.elts])
                if any(not isinstance(e, dict) for e in v):
                    raise self.err("lore: строки или словари-компоненты", x)
            else:
                v = nbt.from_ast(x, err)
            if k == "enchantments" and isinstance(v, dict):
                v = {nbt.full_id(e): lv for e, lv in v.items()}
            comps[nbt.ITEM_SUGAR[k]] = v
        if "components" in kw:
            c = nbt.from_ast(kw["components"], err)
            if not isinstance(c, dict):
                raise self.err("components: словарь", kw["components"])
            for k, v in c.items():
                comps[nbt.full_id(k)] = v
        count = self.ctor_number("item", kw["count"]) if "count" in kw else 1
        dv = self.number_lit(kw["data_version"]) if "data_version" in kw else nbt.DATA_VERSION
        for nm, x in (("count", count), ("data_version", dv)):
            if x != int(x) or not -2 ** 31 <= x < 2 ** 31:
                raise self.err(f"item: {nm} - целое число в пределах int", node)
        tag = {"DataVersion": int(dv), "id": nbt.full_id(iid), "count": int(count)}
        if comps:
            tag["components"] = comps
        return nbt.encode_item(tag)

    # ---------- f-строки и формулы ----------

    _BIN = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/", ast.FloorDiv: "//", ast.Mod: "%",
            ast.Pow: "^", ast.LShift: "<<", ast.RShift: ">>", ast.BitAnd: "&", ast.BitXor: "~", ast.BitOr: "|"}
    _CMP = {ast.Lt: "<", ast.LtE: "<=", ast.Gt: ">", ast.GtE: ">=", ast.Eq: "==", ast.NotEq: "!="}
    _UN = {ast.USub: "-", ast.UAdd: "+", ast.Not: "!", ast.Invert: "~"}

    def numeric_expr(self, node) -> bool:
        """Похоже на число: в формуле нет текста, предметов и прочих значений
        (строка-имя в game["k"] / x["ключ"] - не текст)."""
        if isinstance(node, ast.Subscript):
            sl = node.slice
            if self.expr_type(node) not in (None, "any", "number"):
                return False
            return self.numeric_expr(node.value) and (
                isinstance(sl, ast.JoinedStr) or (isinstance(sl, ast.Constant) and isinstance(sl.value, str))
                or self.numeric_expr(sl))
        if isinstance(node, ast.JoinedStr) or (isinstance(node, ast.Constant) and isinstance(node.value, str)):
            return False
        if isinstance(node, ast.Name) and self.expr_type(node) not in (None, "any", "number"):
            return False  # t: text
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in CONSTRUCTORS:
            return False
        if isinstance(node, (ast.List, ast.Dict, ast.Tuple)):
            return False
        if self.action_result(node) is not None:
            return True
        return all(self.numeric_expr(x) for x in ast.iter_child_nodes(node) if isinstance(x, ast.expr))

    def has_calls(self, node) -> bool:
        """Есть вызов функции со значением или конструктор объекта (их нельзя считать заранее)."""
        return any(isinstance(x, ast.Call) and (self.is_fn_value(x) or self.ctor_class(x) is not None)
                   for x in walk(node))

    def math_const(self, node) -> bool:
        """PI и E - числа, если в коде нет своей переменной с таким именем."""
        return isinstance(node, ast.Name) and node.id in P.MATH_CONSTS and not (
            node.id in self.stored or node.id in self.params or node.id in self.local_decl or node.id in self.decl
            or node.id in self.consts)

    def is_formula(self, node) -> bool:
        """Выражение, которое станет числом-формулой: a + 1, -x, floor(x), len(l), a if c else b, ..."""
        if isinstance(node, (ast.BinOp, ast.BoolOp, ast.Compare, ast.IfExp)):
            return True
        if isinstance(node, ast.UnaryOp) or self.math_const(node):
            return True
        return isinstance(node, ast.Call) and isinstance(node.func, ast.Name) \
            and (node.func.id in P.MATH_FUNCS or node.func.id == "len")

    def formula_text(self, node) -> str:
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "len":
            return P.to_text([self.ph_atom(node)])
        return P.MATH + P.math_text(self.mtree(node)) + ")"

    def fstring(self, node: ast.JoinedStr) -> str:
        segs = []
        for v in node.values:
            if isinstance(v, ast.Constant):
                segs.append(v.value)
            elif isinstance(v, ast.FormattedValue):
                if v.conversion != -1 or v.format_spec is not None:
                    raise self.err("в f-строке нет !r, !s и форматов :...", v)
                segs.append(self.fv(v.value))
            else:
                raise self.err("f-строка: неподдерживаемая часть", v)
        return P.to_text(segs)

    def ph_ref(self, node):
        """Переменная в плейсхолдере: x / game["имя"] / game[f"..."] -> Ph(var)."""
        if isinstance(node, ast.Name) and node.id in self.var_params:
            t = self.tmp()
            self.pre.append(self.set_op(t, self.variable(node)))
            return P.Ph("var", "line", [t["variable"]])
        if self.is_const_name(node) or self.math_const(node):
            return None
        if isinstance(node, ast.Name) and node.id not in SCOPES and node.id != "_":
            return P.Ph("var", self.scope_of(node.id), [node.id])
        if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name) and node.value.id in SCOPES:
            name = self.str_value(node.slice, "строка-имя переменной")
            if lit_has(name, ")"):  # сервер закончит имя на первой ")": копия во временную
                t = self.tmp()
                self.pre.append(self.set_op(t, self.variable(node)))
                return P.Ph("var", "line", [t["variable"]])
            return P.Ph("var", node.value.id, [name])
        return None

    def fv(self, e):
        e = self.lazy_temp(self.fold_const(e))
        literal_math = isinstance(e, (ast.BinOp, ast.UnaryOp)) and not any(
            isinstance(x, ast.Name) for x in walk(e))
        c = None if literal_math else self.const_value(e)
        if c is not None:
            return num_text(c) if isinstance(c, (int, float)) else c
        r = self.ph_ref(e)
        if r is not None:
            return r
        a = self.ph_atom(e)
        if a is not None:
            return a
        return P.MATH + P.math_text(self.mtree(e)) + ")"

    def ph_atom(self, e):
        """len(x), x[0], x["k"], value.x(), placeholder.random, f() -> плейсхолдер или None."""
        if self.is_fn_value(e):  # функция со значением: вызов до инструкции, здесь - её результат
            v = self.inline_value(e, True) if self.is_inline(e) else self.call_value(e)
            return P.Ph("var", v["scope"], [v["variable"]])
        if isinstance(e, ast.Call) and isinstance(e.func, ast.Name) and e.func.id == "len":
            if len(e.args) != 1 or e.keywords:
                raise self.err("len(переменная)", e)
            r = self.ph_ref(e.args[0])
            if r is None and self.is_fn_value(e.args[0]):  # len(f(x)), len(m.keys())
                v = self.value(e.args[0])
                r = P.Ph("var", v["scope"], [v["variable"]])
            if r is None:
                raise self.err("len: нужна переменная", e)
            return P.Ph("length", r.scope, r.arg)
        if isinstance(e, ast.Subscript) and isinstance(e.value, ast.Name) and e.value.id in self.var_params \
                and not isinstance(e.slice, ast.Tuple):
            t = self.tmp()
            self.pre.append(self.get_item(e, t))
            return P.Ph("var", "line", [t["variable"]])
        if isinstance(e, ast.Subscript) and not (isinstance(e.value, ast.Name) and e.value.id in SCOPES):
            r = self.ph_ref(e.value)
            k = e.slice
            if r is not None and isinstance(k, ast.Constant) and not isinstance(k.value, bool) \
                    and not any(isinstance(x, str) and lit_has(x, ",") for x in r.arg):
                if isinstance(k.value, int) and k.value >= 0:
                    return P.Ph("index", r.scope, r.arg + [f",{k.value}"])
                if isinstance(k.value, str) and k.value and not lit_has(k.value, ",)"):
                    return P.Ph("entry", r.scope, r.arg + [f",{k.value}"])
            if isinstance(k, ast.Tuple):
                raise self.err("в плейсхолдере: один элемент x[i]", e)
            # индекс из переменной или формулы, ключ с запятой: элемент берётся действием во временную
            t = self.tmp()
            self.pre.append(self.get_item(e, t))
            return P.Ph("var", "line", [t["variable"]])
        if isinstance(e, ast.Call):
            gid = self.game_value_id(e.func)
            raw = isinstance(e.func, ast.Name) and e.func.id == "value"
            if gid is not None or raw:
                args = list(e.args)
                if raw:
                    if not args:
                        raise self.err('value("id")', e)
                    gid = self.const_str(args.pop(0), "строка-id игрового значения")
                if args:
                    raise self.err("у игрового значения только select=", e)
                sel = None
                for k, v in self.call_kwargs(e).items():
                    if k != "select":
                        raise self.err(f"неизвестный аргумент {k}", v)
                    sel = self.sel(v)
                return P.Ph("val", None, [gid if sel is None else f"{gid},{sel}"])
            if isinstance(e.func, ast.Name) and e.func.id == "placeholder":
                return P.Simple(self.const_str(e.args[0]) if len(e.args) == 1 else "")
        if isinstance(e, ast.Attribute) and isinstance(e.value, ast.Name) and e.value.id == "placeholder":
            t = f"%{e.attr}%"
            if t not in P.SIMPLE:
                raise self.err(f"нет плейсхолдера {t}", e)
            return P.Simple(t)
        return None

    def segment(self, e):
        """Текст однострочного узла (быстрее ast.get_source_segment, который каждый раз режет весь файл)."""
        ln, end = getattr(e, "lineno", None), getattr(e, "end_lineno", None)
        if ln is None or getattr(e, "end_col_offset", None) is None:
            return None  # узел создан компилятором
        if end != ln or not 0 < ln <= len(self.src_lines):
            return ast.get_source_segment(self.src, e)
        b = self.src_lines[e.lineno - 1].encode("utf-8")
        return b[e.col_offset:e.end_col_offset].decode("utf-8", "replace")

    def mtree(self, e):
        """Выражение Python -> дерево формулы %math."""
        e = self.lazy_temp(self.fold_const(e))
        if isinstance(e, ast.Constant):
            v = e.value
            if isinstance(v, bool) or not isinstance(v, (int, float)):
                raise self.err("в формуле только числа, переменные и функции", e)
            src = self.segment(e)
            if src and P._NUM_RE.fullmatch(src):
                return ("num", src)
            r = repr(v)
            if not P._NUM_RE.fullmatch(r):
                raise self.err(f"число {r} не записать в формулу", e)
            return ("num", r)
        if isinstance(e, ast.Name):
            if e.id in SCOPES or e.id == "_":
                raise self.err(f"{e.id} в формуле", e)
            self.check_var("number", e, "в формуле")
            if self.is_const_name(e):
                return self.mtree(self.consts[e.id])
            if e.id in self.var_params or e.id in P.MATH_CONSTS and not self.math_const(e):
                return ("ph", self.ph_ref(e))  # своя переменная E: голое имя в формуле - число Эйлера
            return ("id", e.id)
        a = self.ph_atom(e)
        if a is not None:
            return ("ph", a)
        if isinstance(e, ast.Subscript):
            r = self.ph_ref(e)
            if r is not None:
                return ("ph", r)
        if isinstance(e, ast.BinOp) and type(e.op) in self._BIN:
            return ("bin", self._BIN[type(e.op)], self.mtree(e.left), self.mtree(e.right))
        if isinstance(e, ast.UnaryOp):
            return ("un", self._UN[type(e.op)], self.mtree(e.operand))
        if isinstance(e, ast.BoolOp):
            op = "&&" if isinstance(e.op, ast.And) else "||"
            t = self.mtree(e.values[0])
            for x in e.values[1:]:
                t = ("bin", op, t, self.mtree(x))
            return t
        if isinstance(e, ast.Compare):
            if len(e.ops) != 1 or type(e.ops[0]) not in self._CMP:
                raise self.err("в формуле одно сравнение < <= > >= == != за раз", e)
            return ("bin", self._CMP[type(e.ops[0])], self.mtree(e.left), self.mtree(e.comparators[0]))
        if isinstance(e, ast.IfExp):
            return ("cond", self.mtree(e.test), self.mtree(e.body), self.mtree(e.orelse))
        if isinstance(e, ast.Call) and isinstance(e.func, ast.Name) and e.func.id in P.MATH_FUNCS:
            args = list(e.args)
            if e.keywords:  # floor(x, digits=2): имена - по сигнатуре из dsl
                fn = getattr(dsl, e.func.id, None)
                try:
                    b = inspect.signature(fn).bind(*args, **self.call_kwargs(e))
                except (TypeError, ValueError) as ex:
                    raise self.err(f"{e.func.id}(...): {sig_error(ex)}", e)
                b.apply_defaults()
                args = [x if isinstance(x, ast.AST) else ast.Constant(x) for x in b.arguments.values()]
            if len(args) > 5 or any(isinstance(x, ast.Starred) for x in args):
                raise self.err("функция формулы: до 5 аргументов", e)
            return ("call", e.func.id, [self.mtree(x) for x in args])
        raise self.err(f"не формула: {ast.unparse(e)}", e)

    # ---------- аргументы действий ----------

    def action_values(self, act: Action | None, node: ast.Call, skip_returns=True, extra_acts=()):
        """values операции из аргументов вызова. Возвращает (values, select)."""
        known = [a for a in act.args if not (skip_returns and a.id in act.returns)] if act else []
        vals = []
        names = set()
        select = None
        if known and known[0].plural and node.args:
            # множественный первый аргумент: все позиционные - его элементы
            a = known[0]
            for x in node.args:
                if isinstance(x, ast.Starred):
                    raise self.err("*аргументы не поддерживаются", x)
            xs = node.args
            if len(xs) == 1 and isinstance(xs[0], ast.List) and spreads(a):  # send_message(["а", "б"])
                xs = xs[0].elts
            vals.append({"name": a.id, "value": {"type": "array", "values": [self.value(x, a, True) for x in xs]}})
            names.add(a.id)
            node = ast.Call(func=node.func, args=[], keywords=node.keywords)
        for i, x in enumerate(node.args):
            if isinstance(x, ast.Starred):
                raise self.err("*аргументы не поддерживаются", x)
            if i >= len(known):
                raise self.err(f"лишний позиционный аргумент для {act.id if act else '?'}", x)
            a = known[i]
            vals.append({"name": a.id, "value": self.value(x, a)})
            names.add(a.id)
        explicit = {k.arg for k in node.keywords if k.arg}  # **{"имя": ...} - сырая форма, без предупреждения
        for k, x in self.call_kwargs(node).items():
            if k == "select":
                select = self.sel(x)
                continue
            name = k
            a = act.arg(k) if act else None
            for ea in extra_acts:
                if a is None and ea is not None:
                    a = ea.arg(k)
            if a is None and k.endswith("_") and keyword.iskeyword(k[:-1]):
                name = k[:-1]
                a = act.arg(name) if act else None
            if a is None and act is not None and k in explicit:
                self.warn(f"у {act.id} нет аргумента {name} (сырой аргумент: **{{{name!r}: ...}})", x)
            if name in names:
                raise self.err(f"аргумент {name} задан дважды", x)
            names.add(name)
            vals.append({"name": name, "value": self.value(x, a)})
        return vals, select

    def near_action(self, name, cls) -> str:
        """; возможно, variable.remove_map_entry - похожие действия класса или то же имя в другом классе."""
        same = [c for c, m in self.m.by_py if m == name]
        if same:
            return "; есть " + ", ".join(f"{c}.{name}" for c in same[:3])
        names = [m for c, m in self.m.by_py if c == cls]
        words = set(name.split("_"))
        near = difflib.get_close_matches(name, names, 3, 0.65)
        near += sorted((m for m in names if m not in near and len(words & set(m.split("_"))) >= 2),
                       key=lambda m: (-len(words & set(m.split("_"))), len(m)))[:3 - len(near)]
        return "; возможно, " + ", ".join(f"{cls}.{m}" for m in near) if near else ""

    def resolve_action(self, node: ast.Call) -> Action | None:
        """player.send_message(...) или player.communication.send_message(...)."""
        f = node.func
        if not isinstance(f, ast.Attribute):
            return None
        base, group = f.value, None
        if isinstance(base, ast.Attribute) and isinstance(base.value, ast.Name) and base.value.id in CLASSES:
            base, group = base.value, base.attr
        if isinstance(base, ast.Name) and base.id in CLASSES:
            act = self.m.by_py.get((base.id, f.attr))
            if act is None:
                raise self.err(f"нет действия {base.id}.{f.attr}" + self.near_action(f.attr, base.id), node)
            if group is not None and act.group != group:
                raise self.err(f"{base.id}.{f.attr} в группе {act.group}, а не {group}", node)
            return act
        return None

    def game_value_id(self, f) -> str | None:
        """value.location или value.location_group.location -> id значения."""
        if not isinstance(f, ast.Attribute):
            return None
        base = f.value
        if isinstance(base, ast.Attribute) and isinstance(base.value, ast.Name) and base.value.id == "value":
            g = self.m.value_groups.get(base.attr)
            if g is None or f.attr not in g:
                raise self.err(f"нет игрового значения value.{base.attr}.{f.attr}", f)
            return g[f.attr]
        if isinstance(base, ast.Name) and base.id == "value":
            gid = self.m.value_py.get(f.attr)
            if gid is None:
                raise self.err(f"нет игрового значения value.{f.attr}", f)
            return gid
        return None

    def target_ref(self, node) -> str | None:
        """target.killer_player -> "killer_player"."""
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "target":
            if node.attr not in self.m.targets:
                raise self.err(f"нет цели target.{node.attr}", node)
            return node.attr
        return None

    def sel(self, node):
        """Значение select=: target.x, строка (сырой вид) или None."""
        t = self.target_ref(node)
        return t if t is not None else self.literal(node)

    def make_op(self, aid, vals, select, **extra):
        op = {"action": aid, "values": vals}
        if select is None and self.default_select is not None:
            act = self.m.actions.get(aid)
            cond = extra.get("conditional")  # elif / while: условие игрока внутри else и repeat_while
            cact = self.m.actions.get(cond.get("action")) if isinstance(cond, dict) else None
            if any(a is not None and a.cls in ("player", "entity") for a in (act, cact)):
                select = self.default_select
        if select is not None:
            op["selection"] = {"type": select}
        op.update(extra)
        return op

    # ---------- условия ----------

    def condition(self, node):
        """Одно условие сервера -> (id условия, values, select, inverted). and/or здесь нельзя."""
        r, pre = self.try_simple(node)
        if r is None:
            raise self.err("здесь нужно одно условие: and/or и цепочки сравнений недоступны", node)
        if pre:
            raise self.err("здесь в условии нельзя вызывать функции и брать элементы списков", node)
        return r

    def try_simple(self, node):
        """-> ((id, values, select, inverted) или None, операции-подготовка)."""
        saved, self.pre = self.pre, []
        try:
            r = self.simple_cond(node)
            return r, self.pre
        finally:
            self.pre = saved

    def cmp_op(self, cid, left, right, inv=False, many=False):
        act = self.m.actions[cid]
        lv = self.value(left, act.arg("value"))
        if cid in ("if_variable_equals", "if_variable_not_equals"):
            elts = right.elts if many else [right]
            rv = {"type": "array", "values": [self.value(x, act.arg("compare"), True) for x in elts]}
        else:
            rv = self.value(right, act.arg("compare"), True)
        return cid, [{"name": "value", "value": lv}, {"name": "compare", "value": rv}], None, inv

    def equal_pairs(self, node, inv):
        """a == 1 or b == 2 - одно условие с парами значений, a == 1 or a == 2 - "равно" с несколькими.
        Все члены считаются сразу, поэтому вызовы и чтение списков остаются лениво, отдельными условиями."""
        parts = [self._push_not(v) for v in node.values]
        if not all(isinstance(p, ast.Compare) and len(p.ops) == 1 for p in parts):
            return None
        is_or = isinstance(node.op, ast.Or)
        if all(isinstance(p.ops[0], ast.NotEq) for p in parts):  # a != 1 and b != 2 -> не (a == 1 or b == 2)
            is_or, inv = not is_or, not inv
        elif not all(isinstance(p.ops[0], ast.Eq) for p in parts):
            return None
        if any(self.has_calls(p) or self.needs_branch(p.left) or self.needs_branch(p.comparators[0]) for p in parts):
            return None
        lefts, rights = [p.left for p in parts], [p.comparators[0] for p in parts]
        saved, self.pre = self.pre, []
        try:
            if is_or and len({ast.dump(x) for x in lefts}) == 1:
                if len(parts) > room("if_variable_equals", "compare"):
                    return None
                r = self.cmp_op("if_variable_equals", lefts[0],
                                ast.List(elts=rights, ctx=ast.Load()), inv, many=True)
                values = [r[1][0]["value"], *r[1][1]["value"]["values"]]
            else:
                act = self.m.actions["if_variable_multiple_equals"]
                if len(parts) > min(room(act.id, "values"), room(act.id, "compares")):
                    return None
                ls = [self.value(x, act.arg("values"), True) for x in lefts]
                rs = [self.value(x, act.arg("compares"), True) for x in rights]
                values = ls + rs
                r = act.id, [{"name": "values", "value": {"type": "array", "values": ls}},
                             {"name": "compares", "value": {"type": "array", "values": rs}},
                             {"name": "compare_type", "value": {"type": "enum", "enum": "ANY" if is_or else "ALL"}}], \
                    None, inv
            return None if self.pre or {} in values else r
        finally:
            self.pre = saved

    def simple_cond(self, node):
        inv = False
        while isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            inv = not inv
            node = node.operand
        if isinstance(node, ast.BoolOp):
            return self.equal_pairs(node, inv)
        if isinstance(node, ast.Compare):
            ops = node.ops
            if len(ops) == 2 and all(isinstance(o, ast.LtE) for o in ops) \
                    and not self.has_calls(node.comparators[1]) \
                    and not (self.has_calls(node.left) and self.has_calls(node.comparators[0])):
                # a <= x <= b; вызовы в конце или в двух местах - по порядку, см. branch
                act = self.m.actions["if_variable_in_range"]
                return "if_variable_in_range", [
                    {"name": "value", "value": self.value(node.comparators[0], act.arg("value"))},
                    {"name": "min", "value": self.value(node.left, act.arg("min"))},
                    {"name": "max", "value": self.value(node.comparators[1], act.arg("max"))}], None, inv
            if len(ops) != 1:
                return None
            op, right = ops[0], node.comparators[0]
            if isinstance(op, (ast.In, ast.NotIn)):
                if isinstance(op, ast.NotIn):
                    inv = not inv
                if isinstance(right, (ast.List, ast.Tuple)):  # x in [1, 2] - "равно" с несколькими значениями
                    return self.cmp_op("if_variable_equals", node.left, right, inv, many=True)
                if isinstance(right, ast.Call) and isinstance(right.func, ast.Attribute) and right.func.attr == "keys" \
                        and not right.args:  # k in m.keys()
                    act = self.m.actions["if_variable_map_has_key"]
                    return act.id, [{"name": "map", "value": self.value(right.func.value, act.arg("map"))},
                                    {"name": "key", "value": {"type": "array", "values": [
                                        self.value(node.left, act.arg("key"), True)]}}], None, inv
                if self.collection(right) == "map":  # k in m
                    act = self.m.actions["if_variable_map_has_key"]
                    return act.id, [{"name": "map", "value": self.value(right, act.arg("map"))},
                                    {"name": "key", "value": {"type": "array", "values": [
                                        self.value(node.left, act.arg("key"), True)]}}], None, inv
                if self.expr_type(right) == "text":  # "а" in s
                    act = self.m.actions["if_variable_text_contains"]
                    return act.id, [{"name": "value", "value": self.value(right, act.arg("value"))},
                                    {"name": "compare", "value": {"type": "array", "values": [
                                        self.value(node.left, act.arg("compare"), True)]}}], None, inv
                act = self.m.actions["if_variable_list_contains_value"]
                return act.id, [{"name": "list", "value": self.value(right, act.arg("list"))},
                                {"name": "values", "value": {"type": "array", "values": [
                                    self.value(node.left, act.arg("values"), True)]}}], None, inv
            cid = COMPARE.get(type(op))
            if cid is None:
                raise self.err(f"оператор {type(op).__name__} не поддерживается", node)
            return self.cmp_op(cid, node.left, right, inv)
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "action":
                raise self.err("action(...) в условии не поддерживается: используйте with action(...)", node)
            act = self.resolve_action(node)
            if act is not None:
                if not act.is_condition:
                    raise self.err(f"не условие: {ast.unparse(node)}", node)
                vals, sel = self.action_values(act, node)
                return act.id, vals, sel, inv
        # иначе - значение "истинно": x != 0 (x, f(), a + b, ...)
        if self.const_value(node) is not None:
            raise self.err("постоянное условие здесь не сворачивается", node)
        return self.cmp_op("if_variable_not_equals", node, ast.Constant(0), inv)

    def const_value(self, node, depth=0):
        """Постоянная Python (литерал, имя из `ИМЯ = ...` вверху файла, выражение из них) или None."""
        if depth > 50:
            return None
        if self.is_const_name(node):
            node = self.consts[node.id]
        if isinstance(node, ast.Constant) and isinstance(node.value, (bool, int, float, str)):
            return node.value
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            x = self.const_value(node.operand, depth + 1)
            if isinstance(x, (int, float)) and not isinstance(x, bool):
                return -x if isinstance(node.op, ast.USub) else x
        if isinstance(node, ast.BinOp):
            a, b = self.const_value(node.left, depth + 1), self.const_value(node.right, depth + 1)
            if isinstance(a, str) and isinstance(b, str) and isinstance(node.op, ast.Add):
                return a + b
            nums = all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in (a, b))
            if nums:
                ops = {ast.Add: lambda: a + b, ast.Sub: lambda: a - b, ast.Mult: lambda: a * b,
                       ast.Div: lambda: a / b, ast.FloorDiv: lambda: a // b, ast.Mod: lambda: a % b}
                f = ops.get(type(node.op))
                try:
                    r = f() if f else None
                except (ZeroDivisionError, OverflowError):
                    return None
                if isinstance(r, float) and not math.isfinite(r):
                    return None  # 1e308 * 10: не сворачивать (в JSON нет Infinity), пусть считает сервер
                return r
        return None

    @staticmethod
    def _push_not(node):
        """not (a and b) -> not a or not b; not not x -> x; цепочка сравнений -> and пар."""
        if isinstance(node, ast.Compare) and len(node.ops) > 1 and \
                not (len(node.ops) == 2 and all(isinstance(o, ast.LtE) for o in node.ops)):
            parts, left = [], node.left
            for o, r in zip(node.ops, node.comparators):
                parts.append(ast.Compare(left=left, ops=[o], comparators=[r], lineno=node.lineno,
                                         col_offset=node.col_offset))
                left = r
            return ast.BoolOp(op=ast.And(), values=parts)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            x = Compiler._push_not(node.operand)
            if isinstance(x, ast.UnaryOp) and isinstance(x.op, ast.Not):
                return Compiler._push_not(x.operand)
            if isinstance(x, ast.BoolOp):
                op = ast.Or() if isinstance(x.op, ast.And) else ast.And()
                return ast.BoolOp(op=op, values=[ast.UnaryOp(op=ast.Not(), operand=v) for v in x.values])
            return ast.UnaryOp(op=ast.Not(), operand=x)
        return node

    def if_op(self, r, then_ops):
        cid, vals, sel, inv = r
        op = self.make_op(cid, vals, sel, operations=then_ops)
        if inv:
            op["is_inverted"] = True
        return op

    def emit_true(self, node, on_true):
        """Операции, которые выполнят on_true, если node истинно (с коротким замыканием and/or)."""
        if not isinstance(node, ast.BoolOp) and any(isinstance(x, ast.Compare) and len(x.ops) > 1
                                                    for x in walk(node)):
            hoisted, node2 = self.hoist_chains(node)  # 0 < f() < 10: f() один раз, здесь же (лениво)
            if hoisted or node2 is not node:
                return hoisted + self.emit_true(node2, on_true)
        node = self._push_not(node)
        c = self.const_value(self.fold_bool(node))  # f() and DEBUG: f() уже посчитана
        if c is not None:
            return list(on_true) if c else []
        if isinstance(node, ast.BoolOp):
            r, pre = self.try_simple(node)
            if r is not None:
                return pre + [self.if_op(r, list(on_true))]
        if isinstance(node, ast.BoolOp) and isinstance(node.op, ast.And):
            ops = on_true
            for v in reversed(node.values):
                ops = self.emit_true(v, ops)
            return ops
        if isinstance(node, ast.BoolOp) and len(on_true) > 1:
            t = self.tmp()
            tn = ast.Name(id=t["variable"], ctx=ast.Load())
            self.params.add(t["variable"])

            return [self.set_num(t, 0)] + self.emit_true(node, [self.set_num(t, 1)]) + [
                self.if_op(self.cmp_op("if_variable_equals", tn, ast.Constant(1)), list(on_true))]
        if isinstance(node, ast.BoolOp):
            first, rest = node.values[0], node.values[1:]
            rest_node = rest[0] if len(rest) == 1 else ast.BoolOp(op=ast.Or(), values=rest)
            h0, first = self.hoist_chains(first) if not isinstance(first, ast.BoolOp) else ([], first)
            r, pre = self.try_simple(first)
            pre = h0 + pre
            if r is None:
                rest_ops = None
            else:
                rest_ops = self.emit_true(rest_node, list(on_true))
            if r is not None:
                return pre + [self.if_op(r, list(on_true)), self.make_op("else", [], None, operations=rest_ops)]
            # первый член - сам and/or: свой флаг, чтобы остальные члены считались, только если он ложен
            t = self.tmp()
            tn = ast.Name(id=t["variable"], ctx=ast.Load())
            self.params.add(t["variable"])

            return h0 + [self.set_num(t, 0)] + self.emit_true(first, [self.set_num(t, 1)]) + [
                self.if_op(self.cmp_op("if_variable_equals", tn, ast.Constant(0)),
                           self.emit_true(rest_node, [self.set_num(t, 1)])),
                self.if_op(self.cmp_op("if_variable_equals", tn, ast.Constant(1)), list(on_true))]
        hoisted, node = self.hoist_chains(node)
        r, pre = self.try_simple(node)
        return hoisted + pre + [self.if_op(r, on_true)]

    def hoist_chains(self, node):
        """0 < f() < 10: средние члены цепочки с вызовами считаются один раз во временные.
        -> (операции подготовки, новое условие)."""
        saved, self.pre = self.pre, []
        comp = self

        class T(ast.NodeTransformer):
            def visit_BoolOp(self, n):  # члены and/or выносятся каждый в своём if (emit_true)
                return n

            def visit_Compare(self, n):
                self.generic_visit(n)
                cs = list(n.comparators)
                if len(n.ops) > 1 and comp.has_calls(n.left) and any(map(comp.has_calls, cs)):
                    t = comp.tmp()  # f() < g() < 3: сначала f()
                    comp.params.add(t["variable"])
                    comp.pre.append(comp.set_op(t, comp.value(n.left)))
                    n.left = ast.Name(id=t["variable"], ctx=ast.Load(), lineno=n.lineno, col_offset=n.col_offset)
                for x in cs if len(n.ops) == 1 else ():  # отложенный член цепочки: посчитать сейчас
                    if isinstance(x, ast.Name) and x.id in comp.lazy_chain:
                        e = comp.lazy_chain.pop(x.id)
                        comp.pre.append(comp.set_op({"type": "variable", "variable": x.id, "scope": "line"}, comp.value(e)))
                if len(n.ops) > 1:
                    for i, x in enumerate(cs[:-1]):
                        if comp.has_calls(x):
                            t = comp.tmp()
                            comp.params.add(t["variable"])
                            if i == 0:  # первый средний член считается всегда
                                comp.pre.append(comp.set_op(t, comp.value(x)))
                            else:  # остальные - только если предыдущие сравнения истинны (как в Python)
                                comp.lazy_chain[t["variable"]] = x
                            cs[i] = ast.Name(id=t["variable"], ctx=ast.Load(), lineno=n.lineno,
                                             col_offset=n.col_offset)
                    n.comparators = cs
                    if len(n.ops) == 2 and all(isinstance(o, ast.LtE) for o in n.ops) and comp.has_calls(cs[-1]):
                        # a <= b <= f(): не if_variable_in_range (он считал бы f() всегда)
                        return ast.BoolOp(op=ast.And(), values=[
                            ast.Compare(left=n.left, ops=[n.ops[0]], comparators=[cs[0]], lineno=n.lineno,
                                        col_offset=n.col_offset),
                            ast.Compare(left=cs[0], ops=[n.ops[1]], comparators=[cs[1]], lineno=n.lineno,
                                        col_offset=n.col_offset)])
                return n

        try:
            node = T().visit(node)
            return self.pre, node
        finally:
            self.pre = saved

    def branch(self, test, then_ops, else_ops=None):
        """if test: then_ops else: else_ops - с разложением and/or/not и подготовкой значений."""
        test = self.fold_bool(test)
        c = self.const_value(test)
        if c is not None:
            return then_ops if c else (else_ops or [])
        hoisted, test = self.hoist_chains(test)
        if hoisted:
            return hoisted + self.branch(test, then_ops, else_ops)
        r, pre = self.try_simple(test)
        if r is not None:
            ops = pre + [self.if_op(r, then_ops)]
            if else_ops is not None:
                ops.append(self.make_op("else", [], None, operations=else_ops))
            return ops
        node = self._push_not(test)
        if else_ops is None and isinstance(node, ast.BoolOp) and isinstance(node.op, ast.And) and \
                not any(isinstance(self._push_not(v), ast.BoolOp) for v in node.values):
            return self.emit_true(node, then_ops)  # and без else - вложенные if
        t = self.tmp()
        flag = ast.Name(id=t["variable"], ctx=ast.Load())
        self.params.add(t["variable"])  # строчная

        ops = [self.set_num(t, 0)] + self.emit_true(node, [self.set_num(t, 1)])
        ops.append(self.if_op(self.cmp_op("if_variable_equals", flag, ast.Constant(1)), then_ops))
        if else_ops is not None:
            ops.append(self.make_op("else", [], None, operations=else_ops))
        return ops

    def fold_bool(self, node):
        """Постоянные в and/or/not условия сворачиваются: DEBUG and x > 1 -> (DEBUG ? x > 1 : ложь).
        Член с вызовом своей функции перед ложной (для or - истинной) постоянной не отбрасывается."""
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            x = self.fold_bool(node.operand)
            c = self.const_value(x)
            if c is not None:
                return ast.copy_location(ast.Constant(not c), node)
            return node if x is node.operand else ast.copy_location(ast.UnaryOp(op=ast.Not(), operand=x), node)
        if isinstance(node, ast.Compare) and any(self.is_const_name(x) or getattr(x, "_known", False)
                                                     for x in walk(node)):
            c = self.known_compare(node)  # WAVES > 5; сравнение одних литералов остаётся как написано
            return node if c is None else ast.copy_location(ast.Constant(c), node)
        if not isinstance(node, ast.BoolOp):
            return node
        is_and = isinstance(node.op, ast.And)
        kept = []
        for v in node.values:
            v = self.fold_bool(v)
            c = self.const_value(v)
            if c is None:
                kept.append(v)
                continue
            if bool(c) == is_and:  # and: истинная постоянная, or: ложная - ничего не меняет
                continue
            if any(self.has_calls(k) for k in kept):  # f() and False: f() всё равно вызывается
                kept.append(ast.copy_location(ast.Constant(c), v))
                break
            return ast.copy_location(ast.Constant(not is_and), node)
        if not kept:
            return ast.copy_location(ast.Constant(is_and), node)
        if len(kept) == 1:
            return kept[0]
        return ast.copy_location(ast.BoolOp(op=node.op, values=kept), node)

    def if_stmt(self, s: ast.If):
        s.test = self.fold_bool(s.test)
        c = self.const_value(s.test)
        if c is not None:  # if DEBUG: - сворачивается при сборке
            return self.body(s.body) if c else self.body(s.orelse)
        r, pre = self.try_simple(s.test)
        if r is None:
            return pre + self.branch(s.test, self.body(s.body), self.body(s.orelse) if s.orelse else None)
        ops = pre + [self.if_op(r, self.body(s.body))]
        orelse = s.orelse
        while orelse:
            # elif: вложенный If на той же колонке, что и родительский; иначе это else: + if
            if len(orelse) == 1 and isinstance(orelse[0], ast.If) and orelse[0].col_offset == s.col_offset:
                e = self.objectify(orelse[0])
                e.test = self.fold_bool(e.test)
                r, pre = self.try_simple(e.test) if self.const_value(e.test) is None else (None, [])
                if r is None or pre:
                    ops.append(self.make_op("else", [], None, operations=self.stmt(e)))
                    break
                cid, vals, sel, inv = r
                ops.append(self.make_op("else", vals, sel, operations=self.body(e.body),
                                        conditional={"action": cid, "is_inverted": inv}))
                s, orelse = e, e.orelse
            else:
                ops.append(self.make_op("else", [], None, operations=self.body(orelse)))
                break
        return ops

    # ---------- инструкции ----------

    def body(self, stmts) -> list:
        ops = []
        for s in stmts:
            ops.extend(self.stmt(s))
        return ops

    def tmp(self):
        self.ntmp += 1
        return {"type": "variable", "variable": f"{TEMP}{self.ntmp}", "scope": "line"}

    def set_op(self, into, v):
        return self.make_op("set_variable_value", [{"name": "variable", "value": into}, {"name": "value", "value": v}],
                            None)

    def set_num(self, into, n):
        return self.set_op(into, {"type": "number", "number": n})

    def result_var(self, fname):
        return {"type": "variable", "variable": RESULT + fname, "scope": "local"}

    def count_calls(self, s) -> int:
        """Сколько вызовов в инструкции может переписать результат функции: вызовы функций со значением,
        а если они есть - и любой другой вызов своей функции или конструктора (он может вызвать ту же)."""
        if not self.returning:
            return 0
        parts = []
        for f in ("test", "iter", "value", "targets", "target", "items"):
            x = getattr(s, f, None)
            if x is not None and not (f == "target" and isinstance(s, ast.For)):
                parts.extend(x if isinstance(x, list) else [x])
        n = other = 0
        for p in parts:
            for x in walk(p):
                if isinstance(x, ast.Call) and isinstance(x.func, ast.Name):
                    if x.func.id in self.returning:
                        n += 1
                    elif x.func.id in self.classes or x.func.id in self.funcs:
                        other = 1
        return n + other if n else 0

    def failed(self, e):
        if str(e) not in map(str, self.errors):  # тело встраиваемой функции разбирается не раз
            self.errors.append(e)

    def stmt(self, s) -> list:
        saved, saved_calls = self.pre, self.calls
        self.pre, self.calls = [], 0
        try:
            s = self.objectify(s)
            self.calls = self.count_calls(s)
            ops = self._stmt(s)
            return self.pre + ops
        except CompileError as e:
            self.failed(e)
            return []
        finally:
            self.pre, self.calls = saved, saved_calls

    def _stmt(self, s) -> list:
        if isinstance(s, ast.Pass):
            return []
        if isinstance(s, ast.Global):  # для редактора: имя из объявления вверху файла
            for nm in s.names:
                if nm not in self.decl and nm not in self.file_aliases:
                    raise self.err(f"global {nm}: переменная должна быть объявлена вверху файла (`{nm}: game`)", s)
            return []
        if isinstance(s, ast.Expr):
            if isinstance(s.value, ast.Constant) and isinstance(s.value.value, str):
                return []
            if isinstance(s.value, ast.Call):
                if getattr(s.value, "_self", None) is not None:  # l.append_value(5): результат в саму l
                    return self.assign(s.value._self, s.value, s)
                if self.is_inline(s.value):
                    ops, v = self.inline_call(s.value)
                    if v is not None and any(isinstance(x, ast.Call) and not self.pure(x) for x in walk(v)):
                        self.pre += ops  # результат не нужен, но вызовы в нём должны выполниться
                        return self.assign(self.tmp(), v, s)
                    return ops
                return [self.call_stmt(s.value)]
            if isinstance(s.value, ast.Constant) and s.value.value is Ellipsis:
                return []
            raise self.err("выражение без действия", s)
        if isinstance(s, ast.Assign):
            if len(s.targets) != 1:
                raise self.err("a = b = c не поддерживается", s)
            return self.assign(s.targets[0], s.value, s)
        if isinstance(s, ast.AnnAssign):
            if is_const_ann(s.annotation):
                raise self.err("постоянные объявляются вверху файла, не в функции", s)
            if isinstance(s.target, ast.Name) and isinstance(s.annotation, ast.Name) and s.annotation.id in SCOPES:
                self.local_decl[s.target.id] = s.annotation.id
                return self.assign(s.target, s.value, s) if s.value is not None else []
            if isinstance(s.target, ast.Name) and isinstance(s.annotation, ast.Name) \
                    and s.annotation.id in self.classes:
                self.obj_types[s.target.id] = s.annotation.id
                return self.assign(s.target, s.value, s) if s.value is not None else []
            if isinstance(s.target, ast.Name) and self.type_name(s.annotation):  # x: number = 5
                self.declare_type(s.target.id, self.type_name(s.annotation), s)
                return self.assign(s.target, s.value, s) if s.value is not None else []
            a = s.annotation
            if isinstance(s.target, ast.Name) and isinstance(a, ast.Subscript) and isinstance(a.value, ast.Name) \
                    and a.value.id in SCOPES and self.type_name(a.slice):  # x: game[number] = 5
                self.local_decl[s.target.id] = a.value.id
                self.declare_type(s.target.id, self.type_name(a.slice), s)
                return self.assign(s.target, s.value, s) if s.value is not None else []
            raise self.err("аннотация: `имя: line/local/game/save`, `имя: Класс`, `имя: number` "
                           "или `имя: game[number]`", s)
        if isinstance(s, ast.AugAssign):
            return self.aug_assign(s)
        if isinstance(s, ast.If):
            return self.if_stmt(s)
        if isinstance(s, ast.While):
            if s.orelse:
                raise self.err("while ... else не поддерживается", s)
            s.test = self.fold_bool(s.test)
            c = self.const_value(s.test)
            if c is not None:
                if not c:
                    return []
                return [self.make_op("repeat_forever", [], None, operations=self.body(s.body))]
            r, pre = self.try_simple(s.test)
            if r is not None and not pre:
                cid, vals, sel, inv = r
                return [self.make_op("repeat_while", vals, sel, operations=self.body(s.body),
                                     conditional={"action": cid, "is_inverted": inv})]
            # условие с подготовкой или and/or: while True + проверка в начале
            stop = self.branch(ast.UnaryOp(op=ast.Not(), operand=s.test),
                               [self.make_op("control_stop_repeat", [], None)])
            return [self.make_op("repeat_forever", [], None, operations=stop + self.body(s.body))]
        if isinstance(s, ast.For):
            return self.for_stmt(s)
        if isinstance(s, ast.With):
            return self.with_stmt(s)
        if isinstance(s, ast.Return):
            ret = self.make_op("control_return_function", [], None)
            if s.value is None:
                return [ret]
            if self.cur_kind != "function":
                raise self.err("return со значением - только в функции", s)
            self.check_type(self.cur_ret, s.value, "return")
            return self.assign(self.result_var(self.cur_name), s.value, s) + [ret]
        if isinstance(s, ast.Break):
            return [self.make_op("control_stop_repeat", [], None)]
        if isinstance(s, ast.Continue):
            return [self.make_op("control_skip_iteration", [], None)]
        raise self.err(f"не поддерживается: {type(s).__name__}", s)

    def with_stmt(self, s):
        if len(s.items) != 1:
            raise self.err("with: одно действие", s)
        item = s.items[0]
        call = item.context_expr
        tg = self.target_ref(call)
        if tg is not None:  # with target.killer: - цель для всех действий внутри
            if item.optional_vars is not None:
                raise self.err("with target.x: без as", s)
            saved, self.default_select = self.default_select, tg
            try:
                ops = self.body(s.body)
            finally:
                self.default_select = saved
            if str(tg).startswith("all_") and any(_sets_own(o) for o in ops):
                self.warn('with target.... меняет цель только у действий: переменная с "%player%" изменится один раз, '
                          'не у каждого игрока. Для каждого - call(процесс(), target_mode="FOR_EACH_IN_SELECTION", '
                          'select=target....) или общий словарь по нику', s)
            return ops
        if not isinstance(call, ast.Call):
            raise self.err("with: ожидался вызов действия или target.<цель>", s)
        if isinstance(call.func, ast.Name) and call.func.id == "action":
            if item.optional_vars is not None:
                raise self.err("with action(...) as - не поддерживается", s)
            op = self.generic(call)
            op["operations"] = self.body(s.body)
            return [op]
        act = self.resolve_action(call)
        if act is None or not act.is_container or act.is_condition:
            raise self.err("with: ожидалось действие-контейнер", s)
        vals, sel = self.action_values(act, call)
        if item.optional_vars is not None:
            vals = self.returns_into(act, item.optional_vars, vals, s)
        return [self.make_op(act.id, vals, sel, operations=self.body(s.body))]

    def for_stmt(self, s):
        if s.orelse:
            raise self.err("for ... else не поддерживается", s)
        it, tg = s.iter, s.target

        def op(aid, vals):
            return [self.make_op(aid, [v for v in vals if v["value"] != {}], None, operations=self.body(s.body))]

        if isinstance(it, ast.Call) and isinstance(it.func, ast.Name) and it.func.id == "range" and not it.keywords:
            a = it.args
            if not 1 <= len(a) <= 3:
                raise self.err("range(конец) / range(начало, конец[, шаг])", it)
            if len(a) == 1 and isinstance(tg, ast.Name) and tg.id == "_":
                act = self.m.actions["repeat_multi_times"]
                return op(act.id, [{"name": "amount", "value": self.value(a[0], act.arg("amount"))}])
            act = self.m.actions["repeat_on_range"]
            start = a[0] if len(a) >= 2 else ast.Constant(0)
            stop = a[1] if len(a) >= 2 else a[0]
            step = a[2] if len(a) == 3 else None
            sn = self.number_or_none(step) if step is not None else None
            if step is not None and sn is None:
                raise self.err("шаг range - число: от его знака зависит конец диапазона", step)
            first = self.value(start, act.arg("start"))  # до конца диапазона: порядок вызовов - как в Python
            end = self.shift(stop, 1 if (sn is not None and sn < 0) else -1)
            vals = [{"name": "variable", "value": self.target(tg)},
                    {"name": "start", "value": first},
                    {"name": "end", "value": end}]
            if step is not None:
                vals.append({"name": "interval", "value": self.value(step, act.arg("interval"))})
            return op(act.id, vals)
        if isinstance(it, ast.Call) and isinstance(it.func, ast.Name) and it.func.id == "enumerate":
            if len(it.args) != 1 or not (isinstance(tg, ast.Tuple) and len(tg.elts) == 2):
                raise self.err("for i, v in enumerate(список)", s)
            act = self.m.actions["repeat_for_each_in_list"]
            if isinstance(tg.elts[1], ast.Name) and self.items_class(it.args[0]) is not None:
                self.obj_types[tg.elts[1].id] = self.items_class(it.args[0])
            return op(act.id, [{"name": "index_variable", "value": self.target(tg.elts[0])},
                               {"name": "value_variable", "value": self.target(tg.elts[1])},
                               {"name": "list", "value": self.value(it.args[0], act.arg("list"))}])
        if isinstance(it, ast.Call) and isinstance(it.func, ast.Attribute) and \
                it.func.attr in ("items", "keys", "values") and not it.args and \
                not (isinstance(it.func.value, ast.Name) and it.func.value.id in CLASSES):
            act = self.m.actions["repeat_for_each_map_entry"]
            m = {"name": "map", "value": self.value(it.func.value, act.arg("map"))}
            if it.func.attr == "items":
                if not (isinstance(tg, ast.Tuple) and len(tg.elts) == 2):
                    raise self.err("for k, v in словарь.items()", s)
                k, v = self.target(tg.elts[0]), self.target(tg.elts[1])
            elif it.func.attr == "keys":
                k, v = self.target(tg), {}
            else:
                k, v = {}, self.target(tg)
            return op(act.id, [{"name": "key_variable", "value": k}, {"name": "value_variable", "value": v}, m])
        act = self.resolve_action(it) if isinstance(it, ast.Call) else None
        if act is not None and (act.is_repeat or not act.returns):
            if not act.is_repeat:
                raise self.err("for: ожидался цикл repeat.<...>(...)", s)
            vals, sel = self.action_values(act, it)
            vals = self.returns_into(act, tg, vals, s)
            return [self.make_op(act.id, vals, sel, operations=self.body(s.body))]
        # for v in список
        if isinstance(tg, ast.Name) and self.items_class(it) is not None:
            self.obj_types[tg.id] = self.items_class(it)
        if self.collection(it) == "map":  # for k in словарь - по ключам, как в Python
            act = self.m.actions["repeat_for_each_map_entry"]
            return op(act.id, [{"name": "key_variable", "value": self.target(tg)},
                               {"name": "map", "value": self.value(it, act.arg("map"))}])
        act = self.m.actions["repeat_for_each_in_list"]
        return op(act.id, [{"name": "value_variable", "value": self.target(tg)},
                           {"name": "list", "value": self.value(it, act.arg("list"))}])

    def number_or_none(self, node):
        if node is None:
            return None
        c = self.const_value(node)
        if isinstance(c, (int, float)) and not isinstance(c, bool):
            return c
        try:
            return self.number_lit(node)
        except CompileError:
            return None

    def shift(self, node, d):
        """Число node + d: постоянная считается сразу, иначе формула."""
        n = self.number_or_none(node)
        if n is not None:
            return {"type": "number", "number": n + d}
        op = ast.Add() if d > 0 else ast.Sub()
        e = ast.BinOp(left=node, op=op, right=ast.Constant(abs(d)))
        return {"type": "number", "number": P.MATH + P.math_text(self.mtree(e)) + ")"}

    def returns_into(self, act, tnode, vals, s):
        rets = act.returns
        if len(rets) == 1 or not isinstance(tnode, ast.Tuple):
            tg = [tnode]
        elif len(tnode.elts) <= len(rets):  # хвостовые результаты можно не писать
            tg = tnode.elts
        else:
            raise self.err(f"{act.id} возвращает {len(rets)} значения: {', '.join(rets)}", s)
        if len(tg) == 1 and rets[1:] == ["variable"]:  # m.remove_map_entry("k"): в m - сам словарь, а не удалённое
            tv = tg[0] if isinstance(tg[0], dict) else self.target(tg[0])
            if tg[0] is tnode and any(v["name"] in ("map", "list") and v["value"] == tv for v in vals):
                return [{"name": "variable", "value": tv}, *vals]
        out = []
        for r, t in zip(rets, tg):
            tv = t if isinstance(t, dict) else self.target(t)
            if tv != {}:
                out.append({"name": r, "value": tv})
        return out + vals

    def is_item(self, node) -> bool:
        """x[i] / m["k"], но не game["имя"]."""
        return isinstance(node, ast.Subscript) and not (isinstance(node.value, ast.Name) and node.value.id in SCOPES)

    def is_key(self, node, base=None) -> bool:
        """Ключ словаря, а не номер в списке: строка, f-строка, значение типа text или основа типа map."""
        if isinstance(node, ast.JoinedStr) or (isinstance(node, ast.Constant) and isinstance(node.value, str)):
            return True
        if self.expr_type(node) == "text":
            return True
        return base is not None and self.collection(base) == "map"

    def get_item(self, node, target):
        """target = x[i] (список) или m["k"] (словарь)."""
        k = node.slice
        if isinstance(k, ast.Tuple):
            raise self.err("несколько индексов - только в разложении: a, b = l[0, 1]", node)
        if self.is_key(k, node.value):
            act = self.m.actions["set_variable_get_map_value"]
            return self.make_op(act.id, [
                {"name": "variable", "value": {"type": "array", "values": [target]}},
                {"name": "map", "value": self.value(node.value, act.arg("map"))},
                {"name": "key", "value": {"type": "array", "values": [self.value(k, act.arg("key"), True)]}}], None)
        act = self.m.actions["set_variable_get_list_value"]
        return self.make_op(act.id, [{"name": "variable", "value": target},
                                     {"name": "list", "value": self.value(node.value, act.arg("list"))},
                                     {"name": "number", "value": self.value(k, act.arg("number"))}], None)

    def set_item(self, node, value):
        if self.const_root(node.value) is not None:
            raise self.err(f"{ast.unparse(node.value)} - постоянная, изменить её нельзя; "
                           f"скопируйте в переменную: x = {ast.unparse(node.value)}", node)
        base = self.variable(node.value)
        if base is None:
            raise self.err("x[i] = ...: слева нужна переменная", node)
        k = node.slice
        if self.is_key(k, node.value):
            act = self.m.actions["set_variable_set_map_value"]
            return self.make_op(act.id, [
                {"name": "variable", "value": base}, {"name": "map", "value": base},
                {"name": "key", "value": {"type": "array", "values": [self.value(k, act.arg("key"), True)]}},
                {"name": "value", "value": {"type": "array", "values": [value]}}], None)
        act = self.m.actions["set_variable_set_list_value"]
        return self.make_op(act.id, [{"name": "variable", "value": base}, {"name": "list", "value": base},
                                     {"name": "number", "value": self.value(k, act.arg("number"))},
                                     {"name": "value", "value": value}], None)

    def action_result(self, node) -> Action | None:
        """Действие с результатом внутри выражения: if variable.locations_distance(a, b) < 2."""
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)):
            return None
        act = self.resolve_action(node)
        return act if act is not None and act.returns and not act.is_condition and not act.is_container else None

    def call_value(self, node):
        """Значение функции из файла: вызов + переменная результата. Действие с результатом - во временную."""
        if isinstance(node.func, ast.Attribute):
            t = self.tmp()
            self.pre.extend(self.assign(t, node, node))
            return t
        self.pre.append(self.call_stmt(node))
        res = self.result_var(self.funcs.get(node.func.id, node.func.id))
        if self.calls > 1:
            t = self.tmp()
            self.pre.append(self.set_op(t, res))
            return t
        return res

    def is_fn_value(self, node) -> bool:
        return isinstance(node, ast.Call) and (isinstance(node.func, ast.Name) and node.func.id in self.returning
                                               or self.action_result(node) is not None)

    def assign(self, tnode, vnode, s) -> list:
        vnode = self.fold_const(vnode)
        if isinstance(tnode, ast.List) and not (isinstance(vnode, ast.Call) and self.resolve_action(vnode) is not None):
            tnode = ast.copy_location(ast.Tuple(elts=tnode.elts, ctx=ast.Store()), tnode)  # [a, b] = [1, 2]
        tdict = tnode if isinstance(tnode, dict) else None
        if tdict is None:
            n = self.key_name(tnode)
            self.check_type(self.var_type(n), vnode, n)
        if tdict is None and self.is_item(tnode):
            act = self.m.actions["set_variable_set_list_value"]
            return [self.set_item(tnode, self.value(vnode, act.arg("value")))]
        if not isinstance(tnode, ast.Tuple):
            vnode = self.computed_ctor(vnode) or vnode
        if isinstance(vnode, ast.Call) and not self.bool_value(vnode):  # x = player.is_sneaking() - 1/0
            act = self.resolve_action(vnode)
            if act is not None:
                if not act.returns:
                    raise self.err(f"{act.id} ничего не возвращает", s)
                if act.is_container or act.is_condition:
                    raise self.err(f"{act.id} нельзя присвоить", s)
                vals, sel = self.action_values(act, vnode)
                vals = self.returns_into(act, tdict if tdict is not None else tnode, vals, s)
                if getattr(vnode, "_one", False) and vals[0]["name"] == act.returns[0] \
                        and vals[0]["value"].get("type") == "variable":
                    vals[0] = dict(vals[0], value={"type": "array", "values": [vals[0]["value"]]})
                return [self.make_op(act.id, vals, sel)]
        if tdict is None and isinstance(tnode, ast.Tuple):
            targets = {"type": "array", "values": [self.target(t, False) for t in tnode.elts]}
            if isinstance(vnode, ast.Tuple):
                if len(vnode.elts) != len(tnode.elts):
                    raise self.err("a, b = x, y: слева и справа поровну значений", s)
                for t, v in zip(tnode.elts, vnode.elts):  # типы - как у обычного присваивания
                    if not self.is_item(t):
                        n = self.key_name(t)
                        self.check_type(self.var_type(n), v, n)
                act = self.m.actions["set_variable_multiple"]
                return [self.make_op("set_variable_multiple", [
                    {"name": "variables", "value": targets},
                    {"name": "values", "value": {"type": "array",
                                                 "values": [self.value(x, act.arg("values"), True) for x in vnode.elts]}},
                ], None)]
            if self.is_item(vnode) and isinstance(vnode.slice, ast.Tuple):  # a, b = l[0, 1] / m["a", "b"]
                keys = vnode.slice.elts
                if len(keys) != len(tnode.elts):
                    raise self.err("a, b = l[0, 1]: слева и справа поровну", s)
                if all(self.is_key(k, vnode.value) for k in keys):
                    act = self.m.actions["set_variable_get_map_value"]
                    return [self.make_op(act.id, [
                        {"name": "variable", "value": targets},
                        {"name": "map", "value": self.value(vnode.value, act.arg("map"))},
                        {"name": "key", "value": {"type": "array", "values": [
                            self.value(k, act.arg("key"), True) for k in keys]}}], None)]
                act = self.m.actions["set_variable_get_list_value_multiple"]
                return [self.make_op(act.id, [
                    {"name": "variable", "value": targets},
                    {"name": "list", "value": self.value(vnode.value, act.arg("list"))},
                    {"name": "number", "value": {"type": "array", "values": [
                        self.value(k, act.arg("number"), True) for k in keys]}}], None)]
            act = self.m.actions["set_variable_destructure_list"]  # a, b = l
            return [self.make_op(act.id, [{"name": "variables", "value": targets},
                                          {"name": "list", "value": self.value(vnode, act.arg("list"))}], None)]
        tv = tdict if tdict is not None else self.target(tnode)
        cls = self.ctor_class(vnode)
        if isinstance(tnode, ast.Name) and isinstance(vnode, (ast.Constant, ast.JoinedStr, ast.BinOp, ast.List,
                                                               ast.Dict, ast.UnaryOp)):
            self.obj_types.pop(tnode.id, None)  # a = Fighter(); a = 5 - больше не объект
        if cls is not None:
            if isinstance(tnode, ast.Name):
                self.obj_types[tnode.id] = cls
            return self.construct(cls, vnode, tv)
        if isinstance(tnode, ast.Name) and isinstance(vnode, ast.Call) and isinstance(vnode.func, ast.Name) \
                and vnode.func.id in self.fn_returns and self.fn_returns[vnode.func.id] in self.classes:
            self.obj_types[tnode.id] = self.fn_returns[vnode.func.id]
        if isinstance(tnode, ast.Name) and self.type_of(vnode) is not None:
            self.obj_types[tnode.id] = self.type_of(vnode)
        if self.is_inline(vnode):
            ops, v = self.inline_call(vnode)
            if v is None:
                raise self.err(f"{vnode.func.id}(...) ничего не возвращает", vnode)
            self.pre += ops
            return self.assign(tnode, v, s)
        if self.is_fn_value(vnode):
            call = self.call_stmt(vnode)
            res = self.result_var(self.funcs.get(vnode.func.id, vnode.func.id))
            return [call, self.set_op(tv, res)]
        if self.is_item(vnode):
            return [self.get_item(vnode, tv)]
        lit = vnode
        while self.is_const_name(lit):  # g = KIT - как g = [..]
            lit = self.consts[lit.id]
        if isinstance(lit, (ast.List, ast.Dict)) and tv.get("type") == "variable":
            return self.build(tv, self.parts(lit))
        act = self.m.actions["set_variable_value"]
        return [self.set_op(tv, self.value(vnode, act.arg("value")))]

    def parts(self, node):
        """[..] или {..} без временной переменной для самого списка; вложенные вычисляются."""
        if isinstance(node, ast.List):
            return {"type": "array", "values": [self.value(x, None, True) for x in node.elts]}
        if None in node.keys:
            raise self.err("** в словаре не поддерживается", node)
        return {"type": "map", "values": {jdump(self.value(k)): self.value(x) for k, x in zip(node.keys, node.values)}}

    def aug_assign(self, s):
        if self.is_item(s.target) and self.has_calls(s.target.slice):
            # l[f()] += 1: индекс считается один раз (иначе f вызовется и при чтении, и при записи)
            key = self.is_key(s.target.slice, s.target.value)
            ti = self.tmp()["variable"]
            self.params.add(ti)
            self.pre.extend(self.assign(ast.Name(id=ti, ctx=ast.Store(), lineno=s.lineno, col_offset=s.col_offset),
                                        s.target.slice, s))  # в подготовку: до чтения l[индекс]
            self.local_types[ti] = "text" if key else "number"
            tgt = ast.Subscript(value=s.target.value, slice=ast.Name(id=ti, ctx=ast.Load()), ctx=ast.Store(),
                                lineno=s.lineno, col_offset=s.col_offset)
            return self.aug_assign(ast.AugAssign(target=tgt, op=s.op, value=s.value, lineno=s.lineno,
                                                 col_offset=s.col_offset))
        if self.is_item(s.target):  # l[i] += 1: взять, изменить, положить
            t = self.tmp()
            tn = ast.Name(id=t["variable"], ctx=ast.Load())
            self.params.add(t["variable"])
            # l[i] += f(): сначала чтение l[i], потом f() (как в Python) - чтение в подготовку перед вызовами
            self.pre.append(self.get_item(s.target, t))
            ops = self.aug_assign(ast.AugAssign(target=tn, op=s.op, value=s.value, lineno=s.lineno,
                                                 col_offset=s.col_offset))
            ops.append(self.set_item(s.target, t))
            return ops
        n = self.key_name(s.target)
        if self.var_type(n) not in (None, "any", "number"):
            raise self.err(f"{n}: {self.var_type(n)}, а составное присваивание - только для чисел", s)
        self.check_type("number", s.value, "составное присваивание")
        tv = self.target(s.target)
        if isinstance(s.op, (ast.Add, ast.Sub)):
            aid = "set_variable_increment" if isinstance(s.op, ast.Add) else "set_variable_decrement"
            act = self.m.actions[aid]
            return [self.make_op(aid, [{"name": "variable", "value": tv},
                                       {"name": "number", "value": self.value(s.value, act.arg("number"))}], None)]
        if isinstance(s.op, (ast.Mult, ast.Div)):
            aid = "set_variable_multiply" if isinstance(s.op, ast.Mult) else "set_variable_divide"
            act = self.m.actions[aid]
            return [self.make_op(aid, [{"name": "variable", "value": tv},
                                       {"name": "value", "value": {"type": "array", "values": [
                                           tv, self.value(s.value, act.arg("value"), True)]}}], None)]
        if isinstance(s.op, ast.Mod):
            act = self.m.actions["set_variable_remainder"]
            return [self.make_op(act.id, [{"name": "variable", "value": tv}, {"name": "dividend", "value": tv},
                                          {"name": "divisor", "value": self.value(s.value, act.arg("divisor"))}], None)]
        raise self.err("составные присваивания: += -= *= /= %=", s)

    def generic(self, node: ast.Call):
        if not node.args:
            raise self.err("action: нужен id действия", node)
        aid = self.const_str(node.args[0], "строка-id действия")
        act = self.m.actions.get(aid)
        kw = self.call_kwargs(node)
        op = {"action": aid}
        cact = None
        if "_conditional" in kw:
            c = self.literal(kw["_conditional"])
            if isinstance(c, str):
                cact = self.m.actions.get(c)
        rest = ast.Call(func=node.func, args=[], keywords=[
            ast.keyword(arg=k, value=v) if py_ident(k) else ast.keyword(arg=None, value=ast.Dict(
                keys=[ast.Constant(k)], values=[v]))
            for k, v in kw.items() if k not in SPECIAL_KW])
        vals, _ = self.action_values(act, rest, skip_returns=False, extra_acts=(cact,)) if (act or cact) else \
            self.action_values(None, rest)
        if "_values" in kw:
            vals = self.literal(kw["_values"])
        op["values"] = vals
        if "select" in kw:
            op["selection"] = {"type": self.sel(kw["select"])}
        if "_selection" in kw:
            op["selection"] = self.literal(kw["_selection"])
        if "_inverted" in kw:
            op["is_inverted"] = self.literal(kw["_inverted"])
        if "_conditional" in kw:
            c = self.literal(kw["_conditional"])
            if isinstance(c, str):
                c = {"action": c, "is_inverted": bool(self.literal(kw["_conditional_inverted"]))
                     if "_conditional_inverted" in kw else False}
            op["conditional"] = c
        return op

    def fn_args_map(self, node: ast.Call, skip=(), obj=None):
        vals = {}

        def put(key, v, at):
            key = jdump(key)
            if key in vals:
                raise self.err(f"аргумент {ast.unparse(at)} задан дважды", at)
            vals[key] = v

        if node.args and isinstance(node.func, ast.Name) and node.func.id not in ("call", "process"):
            params = self.fn_params.get(node.func.id)
            if params is None:
                raise self.err(f"аргументы {node.func.id}: функции нет в файлах - передавайте по имени", node)
            if len(node.args) > len(params):
                raise self.err(f"у {node.func.id} {len(params)} параметров", node)
            pt = self.fn_ptypes.get(node.func.id) or []
            for i, (p, x) in enumerate(zip(params, node.args)):
                if obj is not None and isinstance(x, ast.Name) and x.id == "__obj":
                    vals[jdump(text(p, "plain"))] = obj
                else:
                    self.check_var(pt[i] if i < len(pt) else None, x, f"{node.func.id}({p})")
                    vals[jdump(text(p, "plain"))] = self.ref_value(node.func.id, i, x)
        for k in node.keywords:
            if k.arg in skip:
                continue
            if k.arg is None:
                if not isinstance(k.value, ast.Dict):
                    raise self.err("**аргументы: нужен словарь-литерал", k.value)
                for kk, vv in zip(k.value.keys, k.value.values):
                    put(self.value(kk), self.value(vv), kk)
            else:
                name = k.arg
                fid0 = node.func.id if isinstance(node.func, ast.Name) else None
                py = self.fn_pynames.get(fid0)
                if py is not None and name in py:
                    name = self.fn_params[fid0][py.index(name)]
                elif py is not None and name not in self.fn_params[fid0]:
                    raise self.err(f"у {fid0} нет параметра {name}", k.value)
                if py is not None:
                    pt = self.fn_ptypes.get(fid0) or []
                    i = self.fn_params[fid0].index(name)
                    self.check_var(pt[i] if i < len(pt) else None, k.value, f"{fid0}({name})")
                put(text(name, "plain"), self.value(k.value) if py is None else self.ref_value(fid0, i, k.value),
                    ast.Name(id=name, lineno=getattr(k.value, "lineno", 1), col_offset=0))
        fid = node.func.id if isinstance(node.func, ast.Name) else None
        if fid in self.fn_required and fid != "call":
            # сервер ищет функцию по полному набору имён: пропущенные необязательные передаются пустыми
            passed = set()
            for k in vals:
                kv = json.loads(k)
                if isinstance(kv, dict) and kv.get("type") == "text":
                    passed.add(kv["text"])
            missing = [p for p in self.fn_required[fid] if p not in passed]
            if missing:
                raise self.err(f"{fid}: не передан обязательный аргумент {', '.join(missing)}", node)
            for p in self.fn_params[fid]:
                if p not in passed:
                    vals[jdump(text(p, "plain"))] = {}
        return {"type": "map", "values": vals}

    def ref_value(self, fid, i, x):
        """Аргумент функции; объект-постоянная для параметра-ссылки - через временную переменную."""
        v = self.value(x)
        if v.get("type") == "variable" or i not in self.fn_refs.get(fid, ()):
            return v
        if self.const_root(x) is None or self.type_of(x) is None:
            return v
        t = self.tmp()
        self.pre.append(self.set_op(t, v))
        return t

    def fn_name(self, node: ast.Call, table: dict, what: str):
        """(значение-имя, вызов с аргументами) для f(...) или call(имя, ...)."""
        f = node.func
        if not isinstance(f, ast.Name):
            raise self.err(f"ожидался вызов {what}", node)
        if f.id == "call":
            if not node.args:
                raise self.err("call: нужно имя", node)
            n = node.args[0]
            if len(node.args) > 1:
                raise self.err("call: аргументы функции только по имени", node)
            if isinstance(n, (ast.Constant, ast.JoinedStr)) and not (isinstance(n, ast.Constant)
                                                                     and not isinstance(n.value, str)):
                return text(self.str_value(n), "plain")
            return self.value(n)
        other, kind = (self.funcs, "функция") if table is self.procs else (self.procs, "процесс")
        if f.id not in table and f.id in other:  # p() как значение, call(f(), настройки)
            raise self.err(f"{f.id} - {kind}: " + ("процесс не возвращает значение" if kind == "процесс"
                                                   else "настройки запуска есть только у процесса, "
                                                        f"добавьте @process перед def {f.id}"), node)
        return text(table.get(f.id, f.id), "plain")

    def start_op(self, name, inner: ast.Call, keywords):
        """Запуск процесса: p(...) или call(p(...), target_mode=..., local_variables_mode=..., select=...)."""
        act = self.m.actions["start_process"]
        vals = [{"name": "process_name", "value": name},
                {"name": "args", "value": self.fn_args_map(inner)}]
        sel = None
        for k in keywords:
            if k.arg == "select":
                sel = self.sel(k.value)
            elif k.arg in ("target_mode", "local_variables_mode"):
                vals.append({"name": k.arg, "value": self.value(k.value, act.arg(k.arg))})
            else:
                raise self.err(f"call: неизвестная настройка запуска {k.arg}", k.value)
        return self.make_op("start_process", vals, sel)

    def call_stmt(self, node: ast.Call):
        f = node.func
        act = self.resolve_action(node)
        if act is not None:
            if act.is_condition:
                raise self.err(f"условие {act.id} вне if/while", node)
            if act.is_container:
                raise self.err(f"{act.id} - блок: используйте for/with", node)
            if act.with_conditional:
                if len(node.args) != 1:
                    raise self.err(f"{act.id}: нужно одно условие", node)
                cid, vals, csel, inv = self.condition(node.args[0])
                if csel is not None:
                    raise self.err("select условия здесь не действует: укажите select у действия", node)
                sel = None
                for k in node.keywords:
                    if k.arg == "select":
                        sel = self.sel(k.value)
                    else:
                        raise self.err(f"лишний аргумент {k.arg}", k.value)
                return self.make_op(act.id, vals, sel, conditional={"action": cid, "is_inverted": inv})
            vals, sel = self.action_values(act, node)
            return self.make_op(act.id, vals, sel)
        if not isinstance(f, ast.Name):
            hint = self.near_action(f.attr, "variable") if isinstance(f, ast.Attribute) else ""
            raise self.err(f"неизвестный вызов {ast.unparse(f)}{hint}", node)
        if f.id == "action":
            return self.generic(node)
        if f.id == "call" and node.args and isinstance(node.args[0], ast.Name) \
                and (node.args[0].id in self.procs or node.args[0].id in self.funcs):  # call(p, настройки) - без скобок
            node.args[0] = ast.copy_location(ast.Call(func=node.args[0], args=[], keywords=[]), node.args[0])
        if f.id == "call" and node.args and isinstance(node.args[0], ast.Call):  # call(p(...), настройки)
            if len(node.args) != 1:
                raise self.err("call(p(...), ...): настройки запуска только по имени", node)
            inner = node.args[0]
            g = inner.func
            if isinstance(g, ast.Name) and g.id == "process":  # call(process("имя", a=1), ...)
                if len(inner.args) != 1:
                    raise self.err("process(\"имя\", a=1): имя процесса и аргументы по имени", inner)
                return self.start_op(self.fn_name(ast.Call(func=ast.Name("call"), args=inner.args, keywords=[]),
                                                  self.procs, "процесса"), inner, node.keywords)
            if isinstance(g, ast.Name) and g.id in self.procs:
                return self.start_op(self.fn_name(inner, self.procs, "процесса"), inner, node.keywords)
            if node.keywords:
                raise self.err("настройки запуска есть только у процесса", node)
            return self.call_stmt(inner)
        if isinstance(f, ast.Name) and f.id in self.procs and f.id not in self.funcs:
            return self.start_op(self.fn_name(node, self.procs, "процесса"), node, [])
        if f.id in CONSTRUCTORS or f.id in TYPES or f.id in ("config", "event", "function", "process", "param"):
            raise self.err(f"{f.id}(...) не действие", node)
        name = self.fn_name(node, self.funcs, "функции")
        return self.make_op("call_function", [{"name": "function_name", "value": name},
                                              {"name": "args", "value": self.fn_args_map(node)}], None)

    # ---------- обработчики ----------

    def decorator(self, fn: ast.FunctionDef):
        """-> (вид, имя/событие, kwargs-узлы)."""
        if not fn.decorator_list:
            return "function", fn.name, {}
        if len(fn.decorator_list) != 1:
            raise self.err("один декоратор: @event.<событие> / @function / @process / @inline", fn)
        d = fn.decorator_list[0]
        if isinstance(d, ast.Name) and d.id in ("function", "process", "inline"):
            return d.id, fn.name, {}
        # @event.player_join  /  @event.player_join(position=3)
        target, kw = (d.func, self.call_kwargs(d)) if isinstance(d, ast.Call) else (d, {})
        ev = None
        if isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name) and target.value.id == "event":
            ev = target.attr
            if ev not in self.m.events:
                raise self.err(f"нет события event.{ev}", d)
        elif isinstance(target, ast.Attribute) and isinstance(target.value, ast.Attribute) \
                and isinstance(target.value.value, ast.Name) and target.value.value.id == "event":
            ev = self.m.event_groups.get(target.value.attr, {}).get(target.attr)
            if ev is None:
                raise self.err(f"нет события event.{target.value.attr}.{target.attr}", d)
        if ev is not None:
            if isinstance(d, ast.Call) and d.args:
                raise self.err("@event.<событие>(...): только настройки по имени", d)
            return "event", ev, kw
        if isinstance(d, ast.Call) and isinstance(d.func, ast.Name) and d.func.id in ("event", "function", "process"):
            if d.func.id == "event":
                if len(d.args) != 1:
                    raise self.err("@event(\"id\") или @event.<событие>", d)
                ev = self.const_str(d.args[0], "строка-id события")
                if ev not in self.m.events:
                    self.warn(f"неизвестное событие {ev}", d)
                return "event", ev, kw
            name = fn.name
            if d.args:
                name = self.literal(d.args[0])
            return d.func.id, name, kw
        raise self.err("ожидался @event.<событие>, @function, @process или @inline", d)

    def parameters(self, fn: ast.FunctionDef):
        a = fn.args
        if a.vararg or a.kwarg or a.kwonlyargs or a.posonlyargs:
            raise self.err("параметры: только обычные name: Type = default", fn)
        defaults = [None] * (len(a.args) - len(a.defaults)) + list(a.defaults)
        out = []
        names = set()
        for i, (p, d) in enumerate(zip(a.args, defaults)):
            if p.arg in names:
                raise self.err(f"параметр {p.arg} задан дважды", p)
            out.append(self.parameter(i, p, d))
            names.add(p.arg)
        return out, names

    def param_type(self, ann):
        """Тип значения параметра для проверки: number, text, ... или None (любой, ссылка, enum, plural)."""
        if isinstance(ann, ast.Name) and ann.id in PARAM_TYPES:
            t = PARAM_TYPES[ann.id]
            return t if t in VAR_TYPES and t != "any" else None
        return None

    def parameter(self, i, p: ast.arg, d):
        name = p.arg
        ann = p.annotation
        tk, vt = "singular", "any"
        if ann is None:
            pass
        elif isinstance(ann, ast.Name) and ann.id == "enum":
            tk = "enum"
        elif isinstance(ann, ast.Name) and ann.id in PARAM_TYPES:
            vt = PARAM_TYPES[ann.id]
        elif isinstance(ann, ast.Name) and ann.id in self.classes:
            vt = "variable"  # объект передаётся ссылкой: метод меняет сам объект
        elif isinstance(ann, ast.Subscript) and isinstance(ann.value, ast.Name) and ann.value.id == "plural" \
                and isinstance(ann.slice, ast.Name) and ann.slice.id in PARAM_TYPES:
            tk, vt = "plural", PARAM_TYPES[ann.slice.id]
        else:
            raise self.err(f"тип параметра: {', '.join(PARAM_TYPES)}, enum или plural[...]", ann)
        kw = {}
        default = d
        has_default = d is not None
        if isinstance(d, ast.Call) and isinstance(d.func, ast.Name) and d.func.id == "param":
            kw = self.call_kwargs(d)
            default = d.args[0] if d.args else None
            has_default = bool(d.args)
        if "name" in kw:
            name = self.const_str(kw.pop("name"))
        desc = self.const_str(kw.pop("description")) if "description" in kw else EMPTY_DESC
        out = {"type": "parameter", "type_key": tk, "description": desc, "name": name}

        def slot(key, dflt):
            if key in kw:
                v = self.literal(kw.pop(key))
                if v is not None:
                    out[key] = v
            else:
                out[key] = dflt

        if tk == "enum":
            slot("slot", i)
            els = []
            given = kw.pop("elements", ast.List(elts=[]))
            if not isinstance(given, (ast.List, ast.Tuple)):
                raise self.err("elements: список enum_element(...)", given)
            for e in given.elts:
                if not (isinstance(e, ast.Call) and isinstance(e.func, ast.Name) and e.func.id == "enum_element"):
                    raise self.err("elements: список enum_element(...)", e)
                ek = self.call_kwargs(e)
                if len(e.args) != 1:
                    raise self.err('enum_element("имя", icon=..., display_name=...)', e)
                el = {"name": self.const_str(e.args[0])}
                el["display_name"] = self.literal(ek["display_name"]) if "display_name" in ek else {"translations": {}}
                if "icon" in ek:
                    el["icon"] = self.const_str(ek["icon"])
                els.append(jdump(el))
            out["elements"] = jdump(els)
            out["default_element"] = self.const_str(kw.pop("default_element")) if "default_element" in kw else ""
        else:
            out["value_type"] = vt
            req = kw.pop("required", None)
            required = self.literal(req) if req is not None else not has_default
            out["is_required"] = "true" if required else "false"
            if tk == "plural":
                ie = kw.pop("ignore_empty_values", None)
                out["ignore_empty_values"] = "false" if (ie is not None and not self.literal(ie)) else "true"
            arg = Arg("p", vt, tk == "plural", None)
            dv = self.literal_value(default, arg) if (has_default and default is not None) else {}
            out["default_value"] = jdump(dv)
            if tk == "plural":
                for key, dflt in (("slots", [i]), ("description_slots", [i + 9])):
                    if key in kw:
                        v = self.literal(kw.pop(key))
                        if v is not None:
                            out[key] = jdump(v)
                    else:
                        out[key] = jdump(dflt)
            else:
                slot("slot", i)
                slot("description_slot", i + 9)
        if kw:
            raise self.err(f"param: неизвестные настройки {sorted(kw)}", d)
        return out

    def handler(self, fn: ast.FunctionDef, kind, name, kw, position):
        if "position" in kw:
            at = kw.pop("position")
            position = self.literal(at)
            if isinstance(position, (bool, str)):
                raise self.err("position: целое число", at)
        h = {"type": kind, "position": position}
        if "custom_data" in kw:
            cd = self.custom_data(kw.pop("custom_data"))
            if cd is not None:
                h["custom_data"] = cd
        self.local_decl = {}
        # тип параметра проверяется при вызове; в теле переменная может получить другое значение
        # (так бывает в рабочих мирах), поэтому строгий тип в теле - только через `x: number`
        self.local_types = {}
        if self.py_globals:
            self.local_decl = dict.fromkeys(python_locals(fn, self.py_globals, self.err, self.warn), "line")
        self.hints = self.find_hints(fn)
        self.cur_ret = self.type_name(fn.returns) if kind == "function" else None
        self.params = set()
        self.pre = []
        self.ntmp = 0
        self.stored = {x.id for x in walk(fn) if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store)
                       and x.id in P.MATH_CONSTS}
        if self.inlines:  # имена локальных переменных прошлых @inline в новой строке свободны
            for nm in self.taken:
                self.consts.pop(nm, None)
            self.taken = set()
            self.used_names = {x.id for x in walk(fn) if isinstance(x, ast.Name)} | {  # и line.x, line["x"]
                x.attr if isinstance(x, ast.Attribute) else x.slice.value
                for x in walk(fn) if isinstance(x, (ast.Attribute, ast.Subscript)) and isinstance(x.value, ast.Name)
                and x.value.id == "line" and (isinstance(x, ast.Attribute) or isinstance(x.slice, ast.Constant))}
        self.cur_kind, self.cur_name = kind, name
        self.obj_types = {a.arg: a.annotation.id for a in fn.args.args
                          if isinstance(a.annotation, ast.Name) and a.annotation.id in self.classes}
        # объекты-параметры (ссылки): плейсхолдер ищет переменную по имени ссылки в строке функции и находит её,
        # только если у вызывающего line-переменная с тем же именем, поэтому поля сначала берутся действием.
        # Обычные `var` остаются как написаны (их поведение на сервере то же, что в исходном коде мира).
        self.var_params = {a.arg for a in fn.args.args if isinstance(a.annotation, ast.Name)
                           and a.annotation.id in self.classes} if kind != "event" else set()
        if kind == "event":
            if fn.args.args:
                raise self.err("у события нет параметров", fn)
            h["event"] = name
        else:
            h["name"] = name
            params, self.params = self.parameters(fn)
            values = {"is_hidden": {"type": "enum", "enum": "TRUE" if (
                "hidden" in kw and self.literal(kw.pop("hidden"))) else "FALSE"}}
            kw.pop("hidden", None)
            if "description" in kw:
                values["description"] = self.literal_value(kw.pop("description"), Arg("d", "text", True, None))
            if "icon" in kw:
                values["icon"] = self.literal_value(kw.pop("icon"))
            if params:
                values["parameters"] = {"type": "array", "values": params}
            if "extra" in kw:
                ex = kw.pop("extra")
                if not isinstance(ex, ast.Dict):
                    raise self.err("extra: словарь", ex)
                for k, v in zip(ex.keys, ex.values):
                    key = self.const_str(k)
                    if isinstance(v, ast.Constant) and v.value is None:
                        values.pop(key, None)
                    elif isinstance(v, ast.List) and key == "parameters":
                        values[key] = {"type": "array", "values": [self.literal_value(x) for x in v.elts]}
                    else:
                        values[key] = self.literal_value(v)
            if self.pre:
                raise self.err("значения по умолчанию и настройки обработчика - готовые значения: вызовы функций, "
                               "элементы списков и условия здесь недоступны", fn)
            h["values"] = [{"name": k, "value": v} for k, v in values.items()]
        if kw:
            raise self.err(f"неизвестные настройки обработчика: {sorted(kw)}", fn)
        h["operations"] = self.body(fn.body)
        return h

    def with_consts(self, v):
        """Подставить постоянные файла в выражение."""
        c = self

        class Sub(ast.NodeTransformer):
            def visit_Name(self, n):
                if n.id in c.imported:
                    return name_node(c.imported[n.id], n)
                return ast.copy_location(copy.deepcopy(c.consts[n.id]), n) if n.id in c.own_consts else n
        return Sub().visit(copy.deepcopy(v))

    def add_const(self, name, v, s):
        """Постоянная: уже заданные постоянные подставляются сразу (как выполнил бы Python сверху вниз)."""
        consts, imported = self.consts, self.imported

        if name in consts:
            raise self.err(f"постоянная {name} задана дважды", s)

        class Sub(ast.NodeTransformer):
            def visit_Name(self, n):
                if isinstance(n.ctx, ast.Load) and n.id in consts:
                    return ast.copy_location(copy.deepcopy(consts[n.id]), n)
                if n.id in imported:
                    return name_node(imported[n.id], n)
                return n

        v = Sub().visit(copy.deepcopy(v))
        if any(isinstance(x, ast.Name) and x.id == name for x in walk(v)):
            raise self.err(f"постоянная {name} ссылается на себя", s)
        self.consts[name] = v
        self.own_consts.add(name)
        if getattr(s, "_const", None) is not None:
            self.const_types[name] = s._const

    def run_comptime(self):
        """Выполнить @compile_time (если разрешено) - до разбора файла."""
        ct = [s for s in self.tree.body if comptime.is_ct_def(s)]
        if ct and not self.compile_time:
            if comptime.forbidden_by_env():
                raise self.err("@compile_time: выполнение Python при сборке запрещено окружением "
                               "(JMCPY_COMPILE_TIME)", ct[0])
            raise self.err("@compile_time: выполнение Python при сборке выключено (безопасность); "
                           "включите: python -m jmcpy compile --compile-time / compile_time=True", ct[0])
        self.used_ct = False
        if self.compile_time and comptime.uses(self.tree, comptime.jmcpy_names()):
            self.used_ct = True
            self.tree = comptime.run(self.tree, self.filename, self.err)

    def collect(self):
        """Верхний уровень файла: настройки, объявления, обработчики."""
        self.defs = []
        self.file_cd = None
        self.has_file_cd = False
        for s in self.tree.body:
            try:
                self.collect_stmt(s)
            except CompileError as e:
                self.failed(e)
        if self.errors:
            raise CompileError.of(self.errors)

    def collect_stmt(self, s):
        if isinstance(s, (ast.Import, ast.ImportFrom, ast.Pass)):
            return
        if isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant) and isinstance(s.value.value, str):
            return
        if isinstance(s, ast.Expr) and isinstance(s.value, ast.Call) and isinstance(s.value.func, ast.Name) \
                and s.value.func.id == "config":
            for k, v in self.call_kwargs(s.value).items():
                if k == "text":
                    self.parsing = self.const_str(v)
                    if self.parsing not in TEXT_PARSINGS:
                        raise self.err(f"config(text=...): {TEXT_PARSINGS}", v)
                elif k == "custom_data":
                    self.file_cd = self.custom_data(v)
                    self.has_file_cd = True
                else:
                    raise self.err(f"config: неизвестная настройка {k}", v)
            return
        s = self.take_init(s)
        if s is None:
            return
        if isinstance(s, ast.AnnAssign) and s.value is None and isinstance(s.target, ast.Name):
            name, a = s.target.id, s.annotation
            of = a.slice if isinstance(a, ast.Subscript) else None
            a = a.value if of is not None else a
            if isinstance(a, ast.Name) and a.id in SCOPES and (of is None or isinstance(of, ast.Name)):
                if self.decl.get(name, a.id) != a.id:
                    raise self.err(f"{name} уже объявлена как {self.decl[name]}", s)
                self.decl[name] = a.id
                if of is None:
                    return
                if self.type_name(of) and of.id not in self.classes:
                    self.declare_type(name, self.type_name(of), s, self.var_types)  # x: game[number]
                else:
                    self.global_obj[name] = of.id  # x: game[Класс]
                return
        if isinstance(s, ast.ClassDef):
            self.collect_class(s)
            return
        if isinstance(s, ast.Assign) and len(s.targets) == 1 and isinstance(s.targets[0], ast.Name):
            self.add_const(s.targets[0].id, s.value, s)  # постоянная: подставляется при сборке
            return
        if isinstance(s, ast.FunctionDef):
            kind, name, kw = self.decorator(s)
            self.add_def(s, kind, name, kw)
            return
        raise self.err("на верхнем уровне: импорт, config(...), объявления `x: game` и обработчики", s)

    def add_def(self, s, kind, name, kw, key=None):
        key = key or s.name
        if key in self.inlines or kind == "inline" and (key in self.funcs or key in self.procs):
            raise self.err(f"{key} определена дважды", s)
        if kind in ("function", "process") and key in self.fn_params:
            self.warn(f"{key} определена дважды", s)
        if kind != "inline":
            self.defs.append((s, kind, name, kw))
        dflts = [None] * (len(s.args.args) - len(s.args.defaults)) + list(s.args.defaults)
        self.fn_params[key] = [self.param_real_name(p, d) for p, d in zip(s.args.args, dflts)]
        self.fn_pynames[key] = [p.arg for p in s.args.args]
        self.fn_ptypes[key] = [self.param_type(p.annotation) for p in s.args.args]
        self.fn_required[key] = [self.param_real_name(p, d) for p, d in zip(s.args.args, dflts)
                                 if self.param_required(d)]
        # ссылки: `var` и объекты; класс может быть из другого файла - лишнее уберёт link()
        self.fn_refs[key] = {k for i, p in enumerate(s.args.args) for k in (i, p.arg)
                             if isinstance(p.annotation, ast.Name) and p.annotation.id not in VAR_TYPES
                             and p.annotation.id not in TYPE_ALIASES and p.annotation.id != "enum"}
        if kind in ("function", "inline") and _returns_value(s.body):
            self.returning.add(key)
        if kind in ("function", "inline") and isinstance(s.returns, ast.Name):
            self.fn_returns[key] = s.returns.id
        if kind == "inline":
            self.inlines[key] = InlineFn(key, s, self)
        if kind == "function":
            self.funcs[key] = name
        elif kind == "process":
            self.procs[key] = name

    def take_init(self, s):
        """`kills = 0`, `kills: game = 0`, `kills: game["имя"] = 0`: начальное значение - отдельно.
        -> объявление без значения или None, если объявлять нечего."""
        if isinstance(s, ast.Assign) and len(s.targets) == 1 and isinstance(s.targets[0], ast.Subscript):
            t = s.targets[0]  # псевдоним уже раскрыт: game["имя"] = 0
            scope = t.value.id if isinstance(t.value, ast.Name) else None
            if isinstance(t.slice, ast.JoinedStr) or isinstance(t.slice, ast.Constant) and "%" in str(t.slice.value):
                raise self.err("начальное значение задаётся при запуске мира, когда игрока ещё нет: "
                               "имя с плейсхолдером здесь не подходит", s)
        elif isinstance(s, ast.AnnAssign) and s.value is not None and isinstance(s.target, ast.Name):
            t, a = s.target, s.annotation
            a = a.value if isinstance(a, ast.Subscript) else a
            scope = a.id if isinstance(a, ast.Name) else None
        else:
            return s
        if scope not in SCOPES:
            return s
        if scope != "game":
            raise self.err(f"начальное значение вверху файла бывает только у game, а не у {scope}: "
                           "присвойте его в обработчике", s)
        self.inits.append((t, s.value, s))
        if isinstance(s, ast.Assign):
            return None
        if t.id in self.decl:
            raise self.err(f"{t.id} объявлена дважды", s)
        if getattr(s, "_py", False):
            self.py_globals.add(t.id)
        return ast.copy_location(ast.AnnAssign(target=t, annotation=s.annotation, value=None, simple=1), s)

    def collect_class(self, c: ast.ClassDef):
        """class Точка: поля и методы. Объект - словарь, метод - функция "Точка.метод" с self по ссылке."""
        if c.keywords or c.decorator_list:
            raise self.err("класс: без декораторов и настроек", c)
        bases = []
        for b in c.bases:
            if not isinstance(b, ast.Name):
                raise self.err("базовый класс - имя класса", b)
            bases.append(b.id)
        info = ClassInfo(c.name, bases)
        if c.name in self.classes or c.name in CLASSES or c.name in RESERVED_GLOBAL:
            raise self.err(f"имя класса {c.name} занято", c)
        self.classes[c.name] = info
        own_fields: dict = {}
        for s in c.body:
            if isinstance(s, ast.Pass) or (isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant)
                                           and isinstance(s.value.value, str)):
                continue
            if isinstance(s, ast.Assign) and len(s.targets) == 1 and isinstance(s.targets[0], ast.Name):
                info.fields[s.targets[0].id] = s.value
                continue
            if isinstance(s, ast.AnnAssign) and isinstance(s.target, ast.Name):
                info.fields[s.target.id] = s.value
                continue
            if isinstance(s, ast.FunctionDef):
                static, kind = False, "function"
                kw = {}
                for d in s.decorator_list:
                    if isinstance(d, ast.Name) and d.id == "staticmethod":
                        static = True
                    elif isinstance(d, ast.Name) and d.id == "inline" and s.name != "__init__":
                        kind = "inline"
                    elif isinstance(d, ast.Call) and isinstance(d.func, ast.Name) and d.func.id == "function" \
                            and not d.args:
                        kw = self.call_kwargs(d)
                    else:
                        raise self.err("у метода: @staticmethod, @inline или @function(настройки)", d)
                name = f"{c.name}.{s.name}"
                fn = ast.FunctionDef(name=name, args=s.args, body=s.body, decorator_list=[], returns=s.returns,
                                     type_params=[], lineno=s.lineno, col_offset=s.col_offset)
                if not static:
                    if not s.args.args:
                        raise self.err("метод: первый параметр self", s)
                    a0 = s.args.args[0]
                    if a0.annotation is None:
                        a0.annotation = ast.Name(id=c.name, ctx=ast.Load())
                else:
                    info.static.add(s.name)
                info.methods[s.name] = name
                if s.name == "__init__" and not static:
                    info.init = InlineFn(name, fn, self)
                    me = s.args.args[0].arg
                    for x in walk(s):  # self.title = ... в __init__ - тоже поле
                        if isinstance(x, ast.Attribute) and isinstance(x.ctx, ast.Store) \
                                and isinstance(x.value, ast.Name) and x.value.id == me:
                            own_fields.setdefault(x.attr, None)
                if not static and _changes_fields(s):
                    info.mutating.add(s.name)
                self.add_def(fn, kind, name, kw, key=name)
                continue
            raise self.err("в классе: поля `x = 0` / `x: number = 0` и методы", s)
        for k in own_fields:
            info.fields.setdefault(k, None)

    def var_method(self, f):
        """x.действие(...) у переменной: действие variable с результатом и первым входом не списком."""
        base = f.value
        if f.attr in NOT_METHODS:
            return None
        if isinstance(base, ast.Name):
            if base.id in NOT_VALUES or base.id in self.classes or base.id in self.funcs or base.id in self.procs \
                    or base.id in SCOPES:
                return None
        elif not (isinstance(base, ast.Subscript) and isinstance(base.value, ast.Name) and base.value.id in SCOPES):
            return None
        if any(f.attr in c.methods for c in self.classes.values()):
            raise self.err(f"{ast.unparse(f)}: метод класса у переменной без типа - объявите тип: "
                           f"`{ast.unparse(base)}: Класс`", f)
        act = self.m.by_py.get(("variable", f.attr))
        if act is None or act.is_condition or act.is_container:
            return None
        ins = [a for a in act.args if a.id not in act.returns]
        if act.id == "set_variable_clear_map":  # m.clear_map(): единственный вход - сама переменная
            return act
        if not ins or ins[0].plural and not (act.returns and any(a.id == "item" for a in ins[1:])):
            return None
        if not act.returns and ins[0].type != "variable":
            return None
        return act

    def class_fields(self, cls, _seen=()) -> dict:
        info = self.classes[cls]
        if _seen and cls in _seen:
            raise CompileError(f"класс {cls} наследует сам себя", None, self.filename)
        out = {}
        for b in info.bases:
            if b not in self.classes:
                raise CompileError(f"нет класса {b}", None, self.filename)
            out.update(self.class_fields(b, (*_seen, cls)))
        out.update({k: v for k, v in info.fields.items() if v is not None or k not in out})
        return out

    def find_method(self, cls, m):
        info = self.classes[cls]
        if m in info.methods:
            return info.methods[m], m in info.static
        for b in info.bases:
            if b in self.classes:
                r = self.find_method(b, m)
                if r:
                    return r
        return None

    def mutates(self, cls, m) -> bool:
        info = self.classes[cls]
        if m in info.methods:
            return m in info.mutating
        return any(self.mutates(b, m) for b in info.bases if b in self.classes)

    def ctor_class(self, node):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in self.classes:
            return node.func.id
        return None

    def construct(self, cls, node, tv) -> list:
        """tv = Класс(...): словарь полей по умолчанию, затем __init__ или поля из аргументов."""
        own = str(tv.get("variable"))
        if any(isinstance(x, ast.Name) and x.id == own or isinstance(x, ast.Constant) and own in str(x.value)
               for a in [*node.args, *node.keywords] for x in walk(a)):  # p = P(p.x + 1): старый p ещё нужен
            t = self.tmp()
            return self.construct(cls, node, t) + [self.set_op(tv, t)]
        fields = self.class_fields(cls)
        dflt = {k: v for k, v in fields.items() if v is not None}
        mp = ast.Dict(keys=[ast.Constant(k) for k in dflt], values=list(dflt.values()))
        ops = self.build(tv, self.parts(mp))
        init = self.find_method(cls, "__init__")
        if init:
            call = ast.Call(func=ast.Name(id=init[0], ctx=ast.Load()),
                            args=[ast.Name(id="__obj", ctx=ast.Load())] + list(node.args), keywords=node.keywords)
            ops.append(self.make_op("call_function", [
                {"name": "function_name", "value": text(init[0], "plain")},
                {"name": "args", "value": self.fn_args_map(call, obj=tv)}], None))
            return ops
        names = list(fields)
        if len(node.args) > len(names):
            raise self.err(f"у {cls} {len(names)} полей", node)
        given = list(zip(names, node.args)) + [(k.arg, k.value) for k in node.keywords]
        for i, (k, v) in enumerate(given):
            if k not in fields:
                raise self.err(f"у {cls} нет поля {k}", v)
            if any(k == x for x, _ in given[:i]):
                raise self.err(f"{cls}: поле {k} задано дважды", v)
            act = self.m.actions["set_variable_set_map_value"]
            ops.append(self.make_op(act.id, [
                {"name": "variable", "value": tv}, {"name": "map", "value": tv},
                {"name": "key", "value": {"type": "array", "values": [text(k, self.parsing)]}},
                {"name": "value", "value": {"type": "array", "values": [self.value(v, act.arg("value"), True)]}}],
                None))
        return ops

    def type_of(self, node):
        if self.is_const_name(node):
            return self.object_class(self.consts[node.id])
        if isinstance(node, ast.Name):
            cls = self.obj_types.get(node.id) or (self.global_obj.get(node.id) if node.id not in self.params
                                                  and node.id not in self.local_decl else None)
            if cls is not None and cls not in self.classes:  # x: game[Foo] без class Foo (в любом файле)
                raise self.err(f"{node.id}: нет типа или класса {cls}", node)
            return cls
        if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name) and isinstance(node.slice, ast.Constant):
            cls = self.scope_types.get((node.value.id, node.slice.value))
            if cls in self.classes:
                return cls
        if isinstance(node, ast.Subscript) and self.const_root(node) is not None:
            v = self.static(node)
            return self.items_class(node.value) if v is None else self.object_class(v)
        return None

    def objectify(self, s):
        """Методы и поля объектов, @inline-вызовы; пока что-то раскрывается - ещё раз."""
        s = self._py_methods(self._objectify(s))
        for _ in range(50):
            if not self.inlines or not self.expand_inlines(s):
                break
            s = self._py_methods(self._objectify(s))
        return s

    def _py_methods(self, s):
        return pymethods.rewrite(self, s) if self.uses_methods else s

    def py_receiver(self, node) -> bool:
        """Значение, у которого метод Python (x.get, "a".join) - не действие модуля и не метод своего класса."""
        if isinstance(node, ast.Name):
            return self.free_name(node.id) and node.id not in NOT_VALUES and node.id not in SCOPES
        return isinstance(node, (ast.Subscript, ast.Call, ast.Constant, ast.JoinedStr, ast.List, ast.Dict))

    def free_name(self, name) -> bool:
        return not (name in self.classes or name in self.funcs or name in self.procs or name in self.inlines)

    def collection(self, node) -> str | None:
        """"map" или "array", если видно, словарь это или список: тип, параметр, присвоенный {} или []."""
        t = self.expr_type(node)
        if t in (None, "any") and isinstance(node, ast.Name):
            if node.id in self.soft_maps and self.global_ref(node.id):
                return "map"
            if not self.global_ref(node.id):
                t = self.hints.get(node.id)
        return t if t in ("map", "array") else None

    def find_hints(self, fn) -> dict:
        """Вид переменных функции по подсказке параметра и по x = {} / x = []; разные присваивания - вид неизвестен."""
        out = {a.arg: self.type_name(a.annotation) for a in fn.args.args if isinstance(a.annotation, ast.Name)}
        for x in walk(fn):
            if isinstance(x, ast.Assign) and len(x.targets) == 1 and isinstance(x.targets[0], ast.Name):
                v = x.value
                head = v.func.id if isinstance(v, ast.Call) and isinstance(v.func, ast.Name) else None
                t = "map" if isinstance(v, ast.Dict) or head == "map" else \
                    "array" if isinstance(v, ast.List) or head in ("list", "array") else None
                if t is not None:
                    n = x.targets[0].id
                    out[n] = t if out.get(n, t) == t else None
        return {k: t for k, t in out.items() if t in ("map", "array")}

    def _objectify(self, s):
        """p.x -> p["x"], p.m(a) -> "Класс.m"(p, a), Класс.m(...) -> "Класс.m"(...) - в выражениях инструкции."""
        lo, hi = getattr(s, "lineno", None), getattr(s, "end_lineno", None)
        if lo is not None and hi is not None and hi - lo < 50 and self.src_lines \
                and not any("." in x for x in self.src_lines[lo - 1:hi]):
            return s  # в исходнике инструкции нет точки - нет и x.attr
        exprs = []
        for _, v in ast.iter_fields(s):
            if isinstance(v, ast.expr):
                exprs.append(v)
            elif isinstance(v, list):
                exprs.extend(x for x in v if isinstance(x, (ast.expr, ast.withitem)))
        if not any(isinstance(x, ast.Attribute) and self.object_attr(x) for e in exprs for x in walk(e)):
            return s  # нечего переписывать (player.x(...), enums.y - почти всегда) - без трансформера
        t = _Objectify(self)
        for name, v in ast.iter_fields(s):
            if isinstance(v, ast.expr):
                setattr(s, name, t.visit(v))
            elif isinstance(v, list) and v and all(isinstance(x, (ast.expr, ast.withitem)) for x in v):
                setattr(s, name, [t.visit(x) for x in v])
        return s

    def object_attr(self, a) -> bool:
        """x.attr, которое может стать полем/методом объекта или действием от переменной."""
        base = a.value
        if isinstance(base, ast.Name):
            return base.id not in NOT_VALUES and base.id not in SCOPES
        return isinstance(base, ast.Subscript) and (isinstance(base.value, ast.Name) and base.value.id in SCOPES
                                                    or self.const_root(base) is not None)

    def param_required(self, d):
        if d is None:
            return True
        if isinstance(d, ast.Call) and isinstance(d.func, ast.Name) and d.func.id == "param":
            for k in d.keywords:
                if k.arg == "required" and isinstance(k.value, ast.Constant):
                    return bool(k.value.value)
            return not d.args
        return False

    def param_real_name(self, p, d):
        if isinstance(d, ast.Call) and isinstance(d.func, ast.Name) and d.func.id == "param":
            for k in d.keywords:
                if k.arg == "name" and isinstance(k.value, ast.Constant) and isinstance(k.value.value, str):
                    return k.value.value
        return p.arg

    def custom_data(self, node):
        v = self.literal(node)
        if v is None:
            return None
        if not isinstance(v, str):
            raise self.err("custom_data: строка", node)
        if len(v) > 256:
            raise self.err(f"custom_data длиннее 256 символов ({len(v)}): сервер обрежет", node)
        return v

    def emit(self, pos=0):
        """-> (обработчики, следующая позиция)."""
        handlers = []
        for s, kind, name, kw in self.defs:
            kw = dict(kw)
            if "custom_data" not in kw and self.has_file_cd and self.file_cd is not None:
                kw["custom_data"] = ast.Constant(self.file_cd)
            try:
                h = self.handler(s, kind, name, kw, pos)
            except CompileError as e:
                self.failed(e)
                continue
            handlers.append(h)
            if isinstance(h["position"], int):
                pos = h["position"] + 1
        return handlers, pos

    def run(self) -> dict:
        link([self])
        handlers, pos = self.emit()
        if self.errors:
            raise CompileError.of(self.errors)
        add_inits([self], handlers, pos)
        data, failed = fit_lines({"handlers": handlers})
        for name in failed:
            self.warn(f"строка {name} шире {WIDEST} блоков и не делится: сервер её не примет")
        return data


_SHARED = ("funcs", "procs", "inlines", "returning", "fn_params", "fn_required", "fn_pynames", "fn_ptypes",
           "fn_refs", "classes", "fn_returns", "scope_types")


def link(comps: list):
    """Собрать объявления всех файлов вместе: функции, классы, перечисления, @inline; вычислить постоянные."""
    for c in comps:
        c.run_comptime()
    enums = link_enums(comps)
    link_imports(comps)
    for c in comps:
        names = {to: d.file_aliases[nm] for to, (d, nm) in c.imported_vars.items() if nm in d.file_aliases}
        if names:
            c.tree = _Aliases(c.filename).run(c.tree, c.src, names)
    where: dict[str, str] = {}
    for c in comps:
        c.collect()
        for d in [*c.funcs, *c.procs, *c.inlines]:
            if d in where:
                raise CompileError(f"{d} определена и в {where[d]}", None, c.filename)
            where[d] = c.filename
    for c in comps:
        import_vars(c)
    for attr in _SHARED:
        whole = type(getattr(comps[0], attr))() if comps else {}
        for c in comps:
            part = getattr(c, attr)
            if attr == "classes":
                for k in part:
                    if k in whole:
                        raise CompileError(f"класс {k} определён дважды", None, c.filename)
            whole.update(part)
        for c in comps:
            setattr(c, attr, whole)
    for cls in comps[0].classes if comps else ():
        comps[0].class_fields(cls)  # нет базового класса или наследование по кругу
    if any(c.own_consts for c in comps):
        for c in comps:  # значения полей - в постоянных своего файла, а объект создают из любого
            for s in c.tree.body:
                if isinstance(s, ast.ClassDef):
                    fields = c.classes[s.name].fields
                    for k, v in fields.items():
                        fields[k] = None if v is None else c.with_consts(v)
    if enums or any(c.own_consts for c in comps):
        resolve_all(comps, enums)
    init_types(comps)


def _deep(f):
    """Слишком глубокое выражение - ошибка сборки, а не падение."""
    @functools.wraps(f)
    def run(*args, **kw):
        try:
            return f(*args, **kw)
        except RecursionError:
            raise CompileError("слишком длинное или глубоко вложенное выражение") from None
    return run


@_deep
def compile_project(files: list[tuple[str, str]], embed_source=False, optimize=False,
                    compile_time=False) -> tuple[dict, list[str]]:
    """Несколько файлов как один код мира: [(путь, исходник)] -> (JSON, предупреждения).

    Файлы идут в порядке путей; функции и процессы видны из всех файлов, объявления `x: game` - в своём файле.
    embed_source: положить сами файлы (с комментариями) в custom_data строк - см. embed.py.
    optimize: убрать лишние блоки - см. optimize.py.
    compile_time: выполнять Python при сборке (@compile_time) - см. comptime.py; по умолчанию выключено.
    """
    comps = [Compiler(src, name, compile_time) for name, src in sorted(files, key=lambda x: x[0].replace("\\", "/"))]
    link(comps)
    handlers, pos, warnings = [], 0, []
    for c in comps:
        hs, pos = c.emit(pos)
        handlers.extend(hs)
        warnings.extend(c.warnings)
    errors = [e for c in comps for e in c.errors]
    if errors:
        raise CompileError.of(errors)
    add_inits(comps, handlers, pos)
    if optimize:
        from .optimize import optimize as opt
        handlers = opt({"handlers": handlers})[0]["handlers"]
    data, failed = fit_lines({"handlers": handlers})
    warnings += [f"строка {n} шире {WIDEST} блоков и не делится: сервер её не примет" for n in failed]
    if embed_source:
        from .embed import embed
        data, w = embed(data, {name.replace("\\", "/"): src for name, src in files}, optimize=optimize,
                        compile_time=any(c.compile_time and c.used_ct for c in comps))
        if w:
            warnings.append(w)
    return data, warnings


@_deep
def compile_source(source: str, filename="<jmcpy>", embed_source=False, compile_time=False) -> dict:
    if embed_source:
        name = filename if filename.endswith(".py") else "main.py"
        return compile_project([(name.replace("\\", "/").rsplit("/", 1)[-1], source)], True,
                               compile_time=compile_time)[0]
    return Compiler(source, filename, compile_time).run()
