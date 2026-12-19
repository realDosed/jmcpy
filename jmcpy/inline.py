"""То, чего в мире нет: постоянные `x: const = ...`, перечисления `class X(Enum)` и функции @inline.

Постоянные и члены перечислений хранятся в Compiler.consts и подставляются в код. Имена с "." и "@"
(`Team.RED`, `MAX@shop.py`) в исходнике записать нельзя, поэтому с переменными они не пересекаются:

- `Team.RED` - член перечисления, `Team[]` - список членов, `Team{}` - словарь "имя -> член";
- `MAX@shop.py` - постоянная файла shop.py, какой её видит тело @inline-функции в другом файле.

Тело @inline-функции выполняется при сборке, пока значения известны: присваивания постоянных, числа, списки,
условия, предметы (см. itemfold.py). Остальное становится действиями на месте вызова.
"""
from __future__ import annotations

import ast
import copy
import re

from . import dsl, itemfold
from .meta import CLASSES, CONSTRUCTORS, RESERVED_GLOBAL, SCOPES
from .placeholders import Ph, parse_text, to_text
from .tree import num_text, walk

CONST_NAMES = ("const", "Final")
NBT_CALLS = {"byte", "short", "long", "float32", "byte_array", "int_array", "long_array", "empty_list"}
BUILTIN = set(RESERVED_GLOBAL) | set(dsl.__all__) | set(CLASSES) | {
    "value", "target", "enums", "event", "range", "enumerate", "super"}
MAX_DEPTH = 40


def clone(node, at=None):
    """Копия выражения. at - узел, чьё место в файле получит копия; без границ текста (он из другого места)."""
    new = copy.deepcopy(node)
    for x in walk(new):
        if at is not None and hasattr(x, "lineno"):
            x.lineno, x.col_offset = getattr(at, "lineno", 1), getattr(at, "col_offset", 0)
        if hasattr(x, "end_lineno"):
            x.end_lineno = x.end_col_offset = None
    return new


def name(s, at=None, ctx=None):
    return ast.Name(id=s, ctx=ctx or ast.Load(), lineno=getattr(at, "lineno", 1),
                    col_offset=getattr(at, "col_offset", 0))


def const(v, at):
    return ast.Constant(v, lineno=getattr(at, "lineno", 1), col_offset=getattr(at, "col_offset", 0))


def is_docstring(s) -> bool:
    return isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant) and isinstance(s.value.value, str)


# ---------- постоянные ----------

def is_const_ann(a) -> bool:
    if isinstance(a, ast.Subscript):
        a = a.value
    return isinstance(a, ast.Name) and a.id in CONST_NAMES


def constants(tree, err):
    """Присваивания вверху файла: `MAX: const = 5` -> постоянная (присваивание с пометкой _const),
    `kills = 0` и `kills: number = 0` -> игровая переменная с начальным значением (пометка _py)."""
    body = []

    def game(t, v, s, ann=None):
        if not isinstance(t, ast.Name):
            raise err("вверху файла: `имя = значение`", s)
        if t.id in RESERVED_GLOBAL:
            raise err(f"имя {t.id} занято", s)
        a = name("game", s)
        if ann is not None:
            a = ast.copy_location(ast.Subscript(value=a, slice=ann, ctx=ast.Load()), s)
        new = ast.copy_location(ast.AnnAssign(target=t, annotation=a, value=v, simple=1), s)
        new._py = True
        body.append(new)

    for s in tree.body:
        if isinstance(s, ast.Assign):
            for t in s.targets:
                if isinstance(t, (ast.Tuple, ast.List)):  # a, b = 1, 2
                    if not isinstance(s.value, (ast.Tuple, ast.List)) or len(s.value.elts) != len(t.elts):
                        raise err("вверху файла: слева и справа поровну значений", s)
                    for x, v in zip(t.elts, s.value.elts):
                        game(x, v, s)
                else:
                    game(t, copy.deepcopy(s.value) if len(s.targets) > 1 else s.value, s)
            continue
        if isinstance(s, ast.AnnAssign) and isinstance(s.target, ast.Name):
            if is_const_ann(s.annotation):
                if s.value is None:
                    raise err(f"у постоянной {s.target.id} нет значения", s)
                new = ast.copy_location(ast.Assign(targets=[s.target], value=s.value), s)
                new._const = s.annotation.slice if isinstance(s.annotation, ast.Subscript) else None
                body.append(new)
                continue
            if s.value is not None and isinstance(s.annotation, ast.Name) and s.annotation.id not in SCOPES:
                game(s.target, s.value, s, s.annotation)  # kills: number = 0
                continue
        body.append(s)
    tree.body = body
    return tree


def python_locals(fn, names, err, warn) -> set:
    """Имена из names (`kills = 0` вверху файла), которые функция присваивает без global: как в Python,
    это другая, строчная переменная. Одно только `kills += 1` меняет переменную файла: другого смысла у него нет."""
    names = names - {a.arg for a in fn.args.args}
    if not names:
        return set()
    plain, skip = {}, set()
    for x in walk(fn):
        if isinstance(x, ast.Global):
            skip |= set(x.names)
        elif isinstance(x, ast.AnnAssign) and isinstance(x.target, ast.Name):
            a = x.annotation.value if isinstance(x.annotation, ast.Subscript) else x.annotation
            if isinstance(a, ast.Name) and a.id in SCOPES:  # x: line - область указана явно
                skip.add(x.target.id)
    targets = {id(x.target) for x in walk(fn) if isinstance(x, ast.AugAssign)}
    for x in walk(fn):
        if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store) and id(x) not in targets:
            plain.setdefault(x.id, x)
    out = set(plain) & names - skip
    for nm in sorted(out):
        warn(f"{nm}: без `global {nm}` это новая строчная переменная, игровая останется прежней", plain[nm])
    return out


# ---------- перечисления ----------

class EnumInfo:
    def __init__(self, name, owner):
        self.name = name
        self.owner = owner                       # Compiler файла, где перечисление объявлено
        self.members: dict[str, ast.AST] = {}

    def type_name(self) -> str | None:
        """Общий тип членов: класс объектов, number, text или None."""
        out = set()
        for v in self.members.values():
            if isinstance(v, ast.UnaryOp):
                v = v.operand
            if isinstance(v, ast.Constant) and not isinstance(v.value, bool):
                out.add("number" if isinstance(v.value, (int, float)) else "text")
            elif isinstance(v, ast.Call) and isinstance(v.func, ast.Name) and v.func.id != "enum":
                out.add(v.func.id)
            else:
                return None
        return out.pop() if len(out) == 1 else None


def is_enum(s) -> bool:
    return isinstance(s, ast.ClassDef) and any(isinstance(b, ast.Name) and b.id == "Enum" for b in s.bases)


def read_enum(c: ast.ClassDef, owner) -> EnumInfo:
    err = owner.err
    if len(c.bases) != 1 or c.keywords or c.decorator_list:
        raise err(f"class {c.name}(Enum): без других базовых классов, настроек и декораторов", c)
    if c.name in BUILTIN:
        raise err(f"имя перечисления {c.name} занято", c)
    info = EnumInfo(c.name, owner)
    last = 0

    class Short(ast.NodeTransformer):  # ранее объявленные члены видны внутри класса по короткому имени
        def visit_Name(self, n):
            return name(f"{c.name}.{n.id}", n) if n.id in info.members else n

    for s in c.body:
        if isinstance(s, ast.Pass) or is_docstring(s):
            continue
        if isinstance(s, ast.Assign) and len(s.targets) == 1 and isinstance(s.targets[0], ast.Name):
            nm, v = s.targets[0].id, s.value
        elif isinstance(s, ast.AnnAssign) and isinstance(s.target, ast.Name) and s.value is not None:
            nm, v = s.target.id, s.value
        else:
            raise err("в перечислении - только `ИМЯ = значение`; методы описываются в классе значения", s)
        if nm in info.members:
            raise err(f"{c.name}.{nm} задан дважды", s)
        if isinstance(v, ast.Call) and isinstance(v.func, ast.Name) and v.func.id == "auto" and not v.args:
            v = ast.copy_location(ast.Constant(last + 1), v)
        if isinstance(v, ast.Constant) and isinstance(v.value, int) and not isinstance(v.value, bool):
            last = v.value
        info.members[nm] = Short().visit(v)
    return info


class _EnumRefs(ast.NodeTransformer):
    """Team.RED, Team["RED"], Team[k], for t in Team, `x: Team` -> внутренние имена."""

    def __init__(self, enums, comp):
        self.enums, self.comp = enums, comp

    def member(self, e, m, at):
        if m not in self.enums[e].members:
            raise self.comp.err(f"в {e} нет {m}; есть: {', '.join(self.enums[e].members) or 'ничего'}", at)
        return name(f"{e}.{m}", at)

    def of(self, n):
        return n.id if isinstance(n, ast.Name) and n.id in self.enums else None

    def visit_Attribute(self, n):
        e = self.of(n.value)
        if e:
            if not isinstance(n.ctx, ast.Load):
                raise self.comp.err(f"{e}.{n.attr}: член перечисления изменить нельзя", n)
            return self.member(e, n.attr, n)
        return self.generic_visit(n)

    def visit_Subscript(self, n):
        e = self.of(n.value)
        if e:
            if not isinstance(n.ctx, ast.Load):
                raise self.comp.err(f"{e}[...]: член перечисления изменить нельзя", n)
            if isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, str):
                return self.member(e, n.slice.value, n)
            n.value = name(e + "{}", n.value)
            n.slice = self.visit(n.slice)
            return n
        return self.generic_visit(n)

    def visit_Call(self, n):
        e = self.of(n.func)
        if e:
            raise self.comp.err(f"{e}(...): член берётся по имени - {e}.ИМЯ или {e}[\"ИМЯ\"]", n)
        return self.generic_visit(n)

    def visit_Name(self, n):
        if n.id not in self.enums:
            return n
        if not isinstance(n.ctx, ast.Load):
            raise self.comp.err(f"{n.id}: имя занято перечислением", n)
        return name(n.id + "[]", n)

    def ann(self, a, other=None):
        """Аннотация: перечисление -> тип его членов."""
        e = self.of(a)
        if e:
            t = self.enums[e].type_name() or other
            return None if t is None else name(t, a)
        if isinstance(a, ast.Subscript):
            e = self.of(a.slice)
            if e:
                a.slice = name(self.enums[e].type_name() or "any", a)
        return a

    def visit_arg(self, n):
        n.annotation = self.ann(n.annotation)
        return n

    def visit_AnnAssign(self, n):
        n.annotation = self.ann(n.annotation, "any")
        if n.value is not None:
            n.value = self.visit(n.value)
        n.target = self.visit(n.target)
        return n

    def visit_Assign(self, n):
        if getattr(n, "_const", None) is not None:
            n._const = self.ann(n._const, "any")
        return self.generic_visit(n)

    def visit_FunctionDef(self, n):
        n.returns = self.ann(n.returns)
        n.args = self.visit(n.args)
        n.body = [self.visit(s) for s in n.body]
        n.decorator_list = [self.visit(d) for d in n.decorator_list]
        return n


def link_enums(comps) -> dict:
    """Собрать перечисления всех файлов и заменить обращения к ним. До collect()."""
    enums: dict[str, EnumInfo] = {}
    for c in comps:
        for s in c.tree.body:
            if is_enum(s):
                if s.name in enums:
                    raise c.err(f"перечисление {s.name} определено дважды", s)
                enums[s.name] = read_enum(s, c)
    if not enums:
        return enums
    rx = re.compile(r"\b(?:" + "|".join(map(re.escape, enums)) + r")\b")
    for c in comps:
        for s in c.tree.body:
            if isinstance(s, (ast.FunctionDef, ast.ClassDef)) and s.name in enums and not is_enum(s):
                raise c.err(f"{s.name}: имя уже занято перечислением", s)
        c.py_enums = {s.name for s in c.tree.body if is_enum(s)}
        c.tree.body = [s for s in c.tree.body if not is_enum(s)]
        if rx.search(c.src):
            c.tree = _EnumRefs(enums, c).visit(c.tree)
    for e in enums.values():
        t = _EnumRefs(enums, e.owner)
        e.members = {k: t.visit(v) for k, v in e.members.items()}
    return enums


def _declares(s) -> bool:
    """x: game, x: save[number], x = 0 - объявление переменной вверху файла."""
    if not isinstance(s, ast.AnnAssign) or not isinstance(s.target, ast.Name):
        return False
    a = s.annotation.value if isinstance(s.annotation, ast.Subscript) else s.annotation
    return isinstance(a, ast.Name) and a.id in SCOPES


def import_vars(c):
    """Объявления, полученные импортом: область, тип и класс - как в файле, где переменная объявлена. После collect()."""
    for to, (d, nm) in c.imported_vars.items():
        if nm in d.decl:
            if to != nm:
                raise c.err(f"{nm} as {to}: переменную можно импортировать только под её именем")
            c.decl.setdefault(to, d.decl[nm])
            for table in ("var_types", "global_obj"):
                if nm in getattr(d, table):
                    getattr(c, table).setdefault(to, getattr(d, table)[nm])
            if nm in d.py_globals:
                c.py_globals.add(to)


def link_imports(comps):
    """from .shop import MAX / *: постоянные и переменные другого файла проекта. До collect()."""
    consts = {c: {s.targets[0].id for s in c.tree.body if hasattr(s, "_const")} for c in comps}
    paths = {c: tuple(re.sub(r"\.py$", "", c.filename.replace("\\", "/")).split("/")) for c in comps}
    exact = {p: c for c, p in paths.items()}
    by_name: dict[str, list] = {}  # последняя часть пути -> файлы
    for d in comps:
        by_name.setdefault(paths[d][-1], []).append(d)

    def module(c, s):
        """Файл проекта, из которого импорт, или None."""
        mod = tuple(s.module.split("."))
        if s.level:
            return exact.get(paths[c][:len(paths[c]) - s.level] + mod)
        found = [d for d in by_name.get(mod[-1], ()) if d is not c and paths[d][-len(mod):] == mod]
        if len(found) > 1 and mod in exact:
            return exact[mod]
        if len(found) > 1 and any(consts[d] for d in found):
            raise c.err(f"{s.module}: подходят файлы " + ", ".join(sorted(d.filename for d in found)), s)
        return found[0] if found else None

    def imports(c):
        for s in c.tree.body:
            if isinstance(s, ast.ImportFrom) and s.module and s.module != "jmcpy":
                d = module(c, s)
                if d is not None:
                    yield s, d

    def defined(c):
        """Все имена верхнего уровня файла."""
        out = set(c.file_aliases)
        for s in c.tree.body:
            if isinstance(s, (ast.FunctionDef, ast.ClassDef)):
                out.add(s.name)
            elif isinstance(s, (ast.Import, ast.ImportFrom)):
                if getattr(s, "module", None) == "jmcpy":
                    continue
                out |= {(a.asname or a.name).split(".")[0] for a in s.names}
            else:
                out |= {x.id for x in walk(s) if isinstance(x, ast.Name) and not isinstance(x.ctx, ast.Load)}
        return out

    links = {c: list(imports(c)) for c in comps}
    if not any(links.values()):
        return
    variables = {c: {nm: (c, nm) for nm in [*c.file_aliases, *(s.target.id for s in c.tree.body if _declares(s))]}
                 for c in comps}
    var_exports: dict = {}

    def exported_vars(c) -> dict:
        """Объявления переменных, которые можно взять из файла: имя -> (файл, имя в нём)."""
        if c not in var_exports:
            out = var_exports[c] = dict(variables[c])
            for s, d in links[c]:
                theirs = exported_vars(d)
                for a in s.names:
                    for nm in theirs if a.name == "*" else [a.name] if a.name in theirs else []:
                        out.setdefault(a.asname or nm, theirs[nm])
        return var_exports[c]
    names = {c: defined(c) for c in comps}
    exports: dict = {}

    def exported(c) -> dict:
        """Постоянные, которые можно взять из файла: свои и импортированные в него."""
        if c not in exports:
            out = exports[c] = {nm: f"{nm}@{c.filename}" for nm in consts[c]}
            for s, d in links[c]:
                theirs = exported(d)
                for a in s.names:
                    for nm in theirs if a.name == "*" else [a.name] if a.name in theirs else []:
                        out.setdefault(a.asname or nm, theirs[nm])
        return exports[c]

    for c in comps:
        own = consts[c] | set(c.file_aliases) | {
            s.target.id if isinstance(s, ast.AnnAssign) else s.name for s in c.tree.body
            if isinstance(s, (ast.FunctionDef, ast.ClassDef)) or isinstance(s, ast.AnnAssign)
            and isinstance(s.target, ast.Name)}
        for s, d in links[c]:
            theirs = exported(d)
            for a in s.names:
                if a.name not in theirs and a.name not in names[d] and "*" not in (a.name, *names[d]) \
                        and a.name not in d.py_enums:
                    raise c.err(f"в {d.filename} нет имени {a.name}", s)
                for nm in theirs if a.name == "*" else [a.name] if a.name in theirs else []:
                    to = a.asname or nm
                    if to not in own:
                        c.imported[to] = theirs[nm]
                    elif a.name != "*":
                        raise c.err(f"{to}: имя уже занято в этом файле", s)
                theirs_vars = exported_vars(d)
                for nm in theirs_vars if a.name == "*" else [a.name] if a.name in theirs_vars else []:
                    to = a.asname or nm
                    if to not in own and to not in c.imported:
                        c.imported_vars.setdefault(to, theirs_vars[nm])
                    elif a.name != "*" and theirs_vars[nm][0] is not c:
                        raise c.err(f"{to}: имя уже занято в этом файле", s)


# ---------- @inline ----------

class InlineFn:
    """Тело @inline-функции (или __init__), не зависящее от файла, где оно используется."""

    def __init__(self, key, fn, owner):
        self.key, self.fn, self.owner = key, fn, owner
        self.ready = False

    def prepare(self):
        if self.ready:
            return self
        self.ready = True
        fn, c = self.fn, self.owner
        self.params = [a.arg for a in fn.args.args]
        self.annotations = [a.annotation for a in fn.args.args]
        dflts = [None] * (len(fn.args.args) - len(fn.args.defaults)) + list(fn.args.defaults)
        body = copy.deepcopy(fn.body)
        if body and is_docstring(body[0]):
            body = body[1:]
        scopes: dict[str, str] = {}

        class Decl(ast.NodeTransformer):  # `x: local` в теле: дальше x - это local["x"]
            def visit_AnnAssign(self, n):
                a = n.annotation.value if isinstance(n.annotation, ast.Subscript) else n.annotation
                if not (isinstance(n.target, ast.Name) and isinstance(a, ast.Name) and a.id in SCOPES):
                    return n
                scopes[n.target.id] = a.id
                if isinstance(n.annotation, ast.Subscript) and isinstance(n.annotation.slice, ast.Name):
                    c.scope_types.setdefault((a.id, n.target.id), n.annotation.slice.id)
                if n.value is None:
                    return ast.copy_location(ast.Pass(), n)
                return ast.copy_location(ast.Assign(targets=[n.target], value=n.value), n)

            def visit_Global(self, n):
                return ast.copy_location(ast.Pass(), n)

        body = [Decl().visit(s) for s in body]
        params, at_file = set(self.params), self.at_file
        params |= python_locals(fn, c.py_globals, c.err, c.warn)

        class Names(ast.NodeTransformer):
            def visit_AnnAssign(self, n):  # в аннотации - типы, не переменные
                n.target = self.visit(n.target)
                if n.value is not None:
                    n.value = self.visit(n.value)
                return n

            def visit_Name(self, n):
                return n if n.id in params else at_file(n, scopes.get(n.id))

        own = params | {x.id for s in body for x in walk(s) if isinstance(x, ast.Name)
                        and not isinstance(x.ctx, ast.Load)}
        self.body = [Names().visit(_Texts(own, c.err).visit(s)) for s in body]
        self.defaults = [None if d is None else self.default(d) for d in dflts]
        self.used: dict[str, int] = {}
        self.stored = set()
        for s in self.body:
            for x in walk(s):
                if isinstance(x, ast.Name):
                    self.used[x.id] = self.used.get(x.id, 0) + 1
                    if not isinstance(x.ctx, ast.Load):
                        self.stored.add(x.id)
        self.single = len(self.body) == 1 and isinstance(self.body[0], ast.Return)
        return self

    def at_file(self, n, scope=None):
        """Имя файла (постоянная, `x: game`) -> запись, понятная в любом файле."""
        c = self.owner
        if scope is None and n.id in c.own_consts:
            if not isinstance(n.ctx, ast.Load):
                raise c.err(f"{n.id} - постоянная, ей нельзя присваивать", n)
            return ast.copy_location(ast.Name(id=f"{n.id}@{c.filename}", ctx=n.ctx), n)
        if scope is None and n.id in c.imported:
            return name(c.imported[n.id], n)
        scope = scope or c.decl.get(n.id)
        if scope is None:
            return n
        return ast.copy_location(ast.Subscript(value=name(scope, n), slice=const(n.id, n), ctx=n.ctx), n)

    def default(self, d):
        if isinstance(d, ast.Call) and isinstance(d.func, ast.Name) and d.func.id == "param":
            d = d.args[0] if d.args else const(None, d)
        fn = self

        class Names(ast.NodeTransformer):
            def visit_Name(self, n):
                return fn.at_file(n)
        return Names().visit(copy.deepcopy(d))


class _Texts(ast.NodeTransformer):
    """"%var_line(a)" в теле -> f"{a}": имена параметров и переменных тела в месте вызова другие."""

    def __init__(self, own, err):
        self.own, self.err = own, err
        self.rx = re.compile(r"(?<!\w)(?:" + "|".join(map(re.escape, sorted(own))) + r")(?!\w)") if own else None

    def parts(self, n):
        out = []
        for x in parse_text(n.value):
            if isinstance(x, Ph) and x.kind == "var" and x.scope == "line" and len(x.arg) == 1 and x.arg[0] in self.own:
                out.append(ast.copy_location(ast.FormattedValue(value=name(x.arg[0], n), conversion=-1), n))
                continue
            s = to_text([x])
            if not isinstance(x, str) and ("%math(" in s or "_line(" in s) and self.rx.search(s):
                raise self.err(f"{s}: в @inline-функции переменные в тексте пишутся через f-строку", n)
            out.append(const(s, n))
        return out

    def visit_Constant(self, n):
        if self.rx is None or not isinstance(n.value, str) or "%" not in n.value:
            return n
        ps = self.parts(n)
        return n if all(isinstance(p, ast.Constant) for p in ps) else ast.copy_location(ast.JoinedStr(values=ps), n)

    def visit_JoinedStr(self, n):
        vs = []
        for v in n.values:
            v = self.visit(v)
            vs += v.values if isinstance(v, ast.JoinedStr) else [v]
        n.values = vs
        return n


class _Rename(ast.NodeTransformer):
    """Имена тела -> имена в месте вызова. pick(имя) -> строка, узел или None (оставить)."""

    def __init__(self, pick):
        self.pick = pick

    def visit_AnnAssign(self, n):
        n.target = self.visit(n.target)
        if n.value is not None:
            n.value = self.visit(n.value)
        return n

    def visit_Call(self, n):
        if not isinstance(n.func, ast.Name):  # имя функции - не переменная
            n.func = self.visit(n.func)
        n.args = [self.visit(a) for a in n.args]
        n.keywords = [self.visit(k) for k in n.keywords]
        return n

    def visit_Name(self, n):
        x = self.pick(n.id)
        if x is None:
            return n
        if isinstance(x, str):
            return ast.copy_location(ast.Name(id=x, ctx=n.ctx), n)
        new = clone(x, n)
        new.ctx = n.ctx
        return new


def ends(stmts) -> bool:
    """Блок всегда заканчивается return."""
    if not stmts:
        return False
    s = stmts[-1]
    return isinstance(s, ast.Return) or isinstance(s, ast.If) and ends(s.body) and ends(s.orelse)


def returns(stmts) -> bool:
    return any(isinstance(x, ast.Return) for s in stmts for x in walk(s))


def on_server(v) -> bool:
    """Текст с плейсхолдером: каким он будет, знает только сервер."""
    return isinstance(v, str) and "%" in v


def compare(op, a, b, value):
    """Сравнить известные значения -> True, False или None (не посчитать)."""
    x, y = value(a), value(b)
    if isinstance(op, (ast.In, ast.NotIn)):
        xs = b.elts if isinstance(b, ast.List) else b.keys if isinstance(b, ast.Dict) else None
        if xs is None or x is None or any(value(e) is None or on_server(value(e)) for e in xs) or on_server(x):
            return None
        r = any(value(e) == x for e in xs)
        return r if isinstance(op, ast.In) else not r
    if x is None or y is None or isinstance(x, str) != isinstance(y, str) or on_server(x) or on_server(y):
        return None
    if isinstance(op, ast.Eq):
        return x == y
    if isinstance(op, ast.NotEq):
        return x != y
    if isinstance(x, str):
        return None
    return {ast.Lt: x < y, ast.LtE: x <= y, ast.Gt: x > y, ast.GtE: x >= y}.get(type(op))


def own_text(v) -> bool:
    """В значении есть текст, который в файлах с разным config(text=...) читается по-разному."""
    return any(isinstance(x, ast.JoinedStr) or isinstance(x, ast.Constant) and isinstance(x.value, str)
               and re.search(r"[&§<{\[]", x.value) for x in walk(v))


def keep_parsing(v, parsing):
    """Постоянная для файла с другим config(text=...): "&aтекст" -> text("&aтекст", "legacy")."""
    def wrap(x):
        if isinstance(x, ast.List):
            x.elts = [wrap(e) for e in x.elts]
        elif isinstance(x, ast.Dict):
            x.values = [wrap(e) for e in x.values]
        elif isinstance(x, ast.Call) and isinstance(x.func, ast.Name) and x.func.id == "item":
            for k in x.keywords:
                if k.arg in ("name", "lore"):
                    k.value = wrap(k.value)
        elif isinstance(x, ast.Constant) and isinstance(x.value, str) and own_text(x):
            return ast.copy_location(ast.Call(func=name("text", x), args=[x, const(parsing, x)], keywords=[]), x)
        return x
    return wrap(clone(v)) if own_text(v) else v


class InlineMixin:
    """Часть Compiler: подстановка @inline-функций и вычисление постоянных."""

    def init_inline(self):
        self.inlines: dict[str, InlineFn] = {}
        self.own_consts: set[str] = set()        # постоянные этого файла
        self.py_globals: set[str] = set()        # kills = 0 вверху файла: для изменения нужен global
        self.inits: list[tuple] = []             # (переменная, начальное значение, инструкция)
        self.soft_maps: set[str] = set()         # stats = {}: stats[k] - ключ словаря
        self.py_enums: set[str] = set()          # перечисления этого файла
        self.imported_vars: dict[str, tuple] = {}  # переменные из импорта: имя -> (файл, имя в нём)
        self.imported: dict[str, str] = {}       # from .shop import MAX: MAX -> "MAX@shop.py"
        self.const_types: dict[str, ast.AST] = {}  # MAX: const[number]
        self.scope_types: dict[tuple, str] = {}  # ("game", "x") -> тип или класс, объявленный в файле функции
        self.fn_refs: dict[str, set] = {}        # def -> номера и имена параметров-ссылок
        self.inline_stack: list[str] = []
        self.heavy: set[tuple] = set()           # вызовы, от которых остаются действия: второй раз не пробуются
        self.taken: set[str] = set()             # имена, занятые телами @inline в текущем обработчике

    # ---------- значения при сборке ----------

    def is_const_name(self, n) -> bool:
        return isinstance(n, ast.Name) and n.id in self.consts and n.id not in self.params \
            and n.id not in self.local_decl

    def const_root(self, n):
        """P[0]["a"] от постоянной P -> имя P или None."""
        while isinstance(n, (ast.Subscript, ast.Attribute)):
            n = n.value
        return n.id if self.is_const_name(n) else None

    def object_class(self, v):
        """Класс объекта-постоянной."""
        c = getattr(v, "_cls", None) or self.ctor_class(v)
        if c is None and self.is_inline(v):
            c = self.fn_returns.get(v.func.id)
            c = c if c in self.classes else None
        return c

    def items_class(self, v):
        """Общий класс элементов постоянного списка или словаря."""
        if self.is_const_name(v):
            v = self.consts[v.id]
        xs = v.elts if isinstance(v, ast.List) else v.values if isinstance(v, ast.Dict) else ()
        out = {self.object_class(self.consts[x.id] if self.is_const_name(x) else x) for x in xs}
        return out.pop() if len(out) == 1 else None

    def static(self, node, depth=0):
        """Значение, известное при сборке, - узел без имён; иначе None."""
        if depth > MAX_DEPTH:
            return None
        depth += 1
        if isinstance(node, ast.Constant):
            return clone(node)
        if self.is_const_name(node):
            v = self.consts[node.id]
            r = self.static(v, depth)
            cls = self.object_class(v)
            if r is not None and cls is not None:
                r._cls = cls
            return r
        if isinstance(node, ast.Subscript):
            if isinstance(node.value, ast.Name) and node.value.id in SCOPES:
                return None
            base = self.static(node.value, depth)
            k = None if base is None else self.static(node.slice, depth)
            v = None if k is None else self.pick_item(base, self.const_value(k))
            return None if v is None else clone(v)
        if isinstance(node, ast.JoinedStr):
            out = []
            for x in node.values:
                if isinstance(x, ast.FormattedValue):
                    if x.conversion != -1 or x.format_spec is not None:
                        return None
                    x = self.static(x.value, depth)
                v = None if x is None else self.const_value(x)
                if v is None or isinstance(v, bool):
                    return None
                out.append(num_text(v) if isinstance(v, (int, float)) else v)
            return const("".join(out), node)
        if isinstance(node, ast.List):
            xs = [self.static(x, depth) for x in node.elts]
            return None if any(x is None for x in xs) else ast.copy_location(ast.List(elts=xs, ctx=ast.Load()), node)
        if isinstance(node, ast.Dict):
            ks = [None if k is None else self.static(k, depth) for k in node.keys]
            vs = [self.static(v, depth) for v in node.values]
            if any(x is None for x in ks + vs):
                return None
            new = ast.copy_location(ast.Dict(keys=ks, values=vs), node)
            if getattr(node, "_cls", None):
                new._cls = node._cls
            return new
        if isinstance(node, ast.IfExp):
            c = self.known_test(node.test)
            return None if c is None else self.static(node.body if c else node.orelse, depth)
        if isinstance(node, ast.UnaryOp):
            v = self.static(node.operand, depth)
            c = None if v is None else self.const_value(ast.UnaryOp(op=node.op, operand=v))
            return None if c is None else const(c, node)
        if isinstance(node, ast.BinOp):
            a, b = self.static(node.left, depth), self.static(node.right, depth)
            if a is None or b is None:
                return None
            if isinstance(node.op, ast.Add) and isinstance(a, ast.List) and isinstance(b, ast.List):
                return ast.copy_location(ast.List(elts=a.elts + b.elts, ctx=ast.Load()), node)
            c = self.const_value(ast.BinOp(left=a, op=node.op, right=b))
            return None if c is None else const(c, node)
        if isinstance(node, ast.Attribute):
            return clone(node) if self.enum_const(node) is not None else None
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            return self.static_call(node, depth)
        return None

    def static_call(self, node, depth):
        if any(isinstance(a, ast.Starred) for a in node.args) or any(k.arg is None for k in node.keywords):
            return None
        f = node.func.id
        if f == "len" and len(node.args) == 1 and not node.keywords:
            v = self.static(node.args[0], depth)
            n = len(v.elts) if isinstance(v, ast.List) else len(v.keys) if isinstance(v, ast.Dict) else \
                len(v.value) if isinstance(v, ast.Constant) and isinstance(v.value, str) \
                and not on_server(v.value) else None
            return None if n is None else const(n, node)
        if f in self.classes:
            return self.static_object(f, node, depth)
        if f not in CONSTRUCTORS and f not in NBT_CALLS:
            return None
        args = [self.static(a, depth) for a in node.args]
        kws = [self.static(k.value, depth) for k in node.keywords]
        if any(x is None for x in args + kws):
            return None
        return ast.copy_location(ast.Call(func=name(f, node), args=args, keywords=[
            ast.keyword(arg=k.arg, value=v) for k, v in zip(node.keywords, kws)]), node)

    @staticmethod
    def pick_item(base, k):
        if isinstance(base, ast.List) and isinstance(k, int) and not isinstance(k, bool) \
                and -len(base.elts) <= k < len(base.elts):
            return base.elts[k]
        if isinstance(base, ast.Dict) and isinstance(k, (str, int, float)) and not isinstance(k, bool):
            for kk, vv in reversed(list(zip(base.keys, base.values))):
                if isinstance(kk, ast.Constant) and kk.value == k:
                    return vv
        return None

    def known_compare(self, n):
        """Сравнение известных значений -> True/False, иначе None."""
        xs = [self.static(x) for x in [n.left] + n.comparators]
        if any(x is None for x in xs):
            return None
        rs = [compare(op, a, b, self.const_value) for op, a, b in zip(n.ops, xs, xs[1:])]
        return None if None in rs else all(rs)

    def known_test(self, test):
        """Условие, известное при сборке, -> True/False, иначе None."""
        comp = self

        class T(ast.NodeTransformer):
            def visit_Compare(self, n):
                c = comp.known_compare(n)
                return n if c is None else const(c, n)

            def visit_Call(self, n):
                return comp.static(n) or n

            def visit_Subscript(self, n):
                return comp.static(n) or n
        c = self.const_value(self.fold_bool(T().visit(copy.deepcopy(test))))
        return None if c is None else bool(c)

    def static_args(self, node):
        """item("stone", name=TITLE): постоянные внутри конструктора значения -> литералы."""
        for a in list(node.args) + [k.value for k in node.keywords]:
            if any(isinstance(x, ast.Name) and x.id in self.consts for x in walk(a)):
                return self.static(node) or node
        return node

    def find_init(self, cls):
        info = self.classes[cls]
        if info.init is not None:
            return info.init
        for b in info.bases:
            r = self.find_init(b) if b in self.classes else None
            if r is not None:
                return r
        return None

    @staticmethod
    def given_args(names, node):
        """Аргументы вызова по именам или None, если они не подходят."""
        if len(node.args) > len(names):
            return None
        out = dict(zip(names, node.args))
        for k in node.keywords:
            if k.arg not in names or k.arg in out:
                return None
            out[k.arg] = k.value
        return out

    def static_object(self, cls, node, depth):
        """Класс(...) с известными при сборке полями -> словарь или None."""
        fields = self.class_fields(cls)
        out = {k: self.static(v, depth) for k, v in fields.items() if v is not None}
        init = self.find_init(cls)
        if init is None:
            given = self.given_args(list(fields), node)
            if given is None:
                return None
            out.update({k: self.static(v, depth) for k, v in given.items()})
        else:
            fn = init.prepare()
            a = fn.fn.args
            given = self.given_args(fn.params[1:], node)
            if given is None or a.kwonlyargs or a.vararg or a.kwarg or a.posonlyargs:
                return None
            for p, d in zip(fn.params[1:], fn.defaults[1:]):
                if p not in given:
                    if d is None:
                        return None
                    given[p] = d
            given = {k: self.static(v, depth) for k, v in given.items()}
            if None in given.values():
                return None
            me = fn.params[0]

            class Sub(ast.NodeTransformer):
                def visit_Attribute(self, n):  # self.x после присваивания
                    if isinstance(n.value, ast.Name) and n.value.id == me and out.get(n.attr) is not None:
                        return clone(out[n.attr], n)
                    return self.generic_visit(n)

                def visit_Name(self, n):
                    return clone(given[n.id], n) if n.id in given else n
            for s in fn.body:
                if isinstance(s, ast.Pass):
                    continue
                t = s.targets[0] if isinstance(s, ast.Assign) and len(s.targets) == 1 else \
                    s.target if isinstance(s, ast.AnnAssign) and s.value is not None else None
                if not (isinstance(t, ast.Attribute) and isinstance(t.value, ast.Name) and t.value.id == me):
                    return None
                out[t.attr] = self.static(Sub().visit(copy.deepcopy(s.value)), depth)
        if None in out.values():
            return None
        d = ast.copy_location(ast.Dict(keys=[const(k, node) for k in out], values=list(out.values())), node)
        d._cls = cls
        return d

    # ---------- вызовы ----------

    def is_inline(self, node) -> bool:
        return isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in self.inlines

    def expand_inlines(self, s) -> bool:
        """Вызовы, от которых остаётся только выражение, заменяются им сразу - в условиях, формулах, f-строках."""
        if not any(self.is_inline(x) for f, v in ast.iter_fields(s) if f not in ("body", "orelse")
                   for e in (v if isinstance(v, list) else [v]) if isinstance(e, ast.AST) for x in walk(e)):
            return False
        comp, changed = self, False
        alone = s.value if isinstance(s, ast.Expr) else None  # f(...) отдельной строкой раскрывает _stmt
        state = ("ntmp", "params", "taken", "warnings", "consts", "obj_types", "local_types")

        class T(ast.NodeTransformer):
            def visit_Call(self, n):
                nonlocal changed
                self.generic_visit(n)
                if not comp.is_inline(n) or n is alone or getattr(n, "_expanded", False):
                    return n
                key = (n.func.id, tuple(None if (x := comp.static(a)) is None else ast.dump(x)
                                        for a in [*n.args, *(k.value for k in n.keywords)]))
                if key in comp.heavy:
                    n._expanded = True
                    return n
                saved = {k: copy.copy(getattr(comp, k)) for k in state}
                ops, v = comp.inline_call(n)
                if not ops and v is not None:
                    changed = True
                    v._known = isinstance(v, ast.Constant)  # if f(2) > 3: условие сворачивается
                    return v
                for k, x in saved.items():
                    setattr(comp, k, x)
                comp.heavy.add(key)
                n._expanded = True  # останутся действия: вызов раскроется на своём месте
                return n

        t = T()
        for f, v in ast.iter_fields(s):
            if isinstance(v, ast.expr):
                setattr(s, f, t.visit(v))
            elif isinstance(v, list) and v and all(isinstance(x, (ast.expr, ast.withitem)) for x in v):
                setattr(s, f, [t.visit(x) for x in v])
        return changed

    def fresh(self, fn, nm) -> str:
        """Имя локальной переменной функции в месте вызова: другой вызов или код рядом его не займёт."""
        base = re.sub(r"\W", "_", f"{fn.key}_{nm}")
        out, i = base, 2
        while out in self.taken or out in self.used_names or out in self.consts or out in self.decl:
            out, i = f"{base}{i}", i + 1
        self.taken.add(out)
        self.params.add(out)
        return out

    def know(self, nm, v):
        """Переменная тела получила известное значение."""
        self.params.discard(nm)
        self.obj_types.pop(nm, None)
        self.consts[nm] = v

    def inline_args(self, fn, node) -> dict:
        """Параметр -> аргумент, в порядке вызова."""
        a = fn.fn.args
        if a.vararg or a.kwarg or a.kwonlyargs or a.posonlyargs:
            raise self.err(f"{fn.key}: параметры @inline - только обычные `имя: тип = значение`", node)
        if any(isinstance(x, ast.Starred) for x in node.args) or any(k.arg is None for k in node.keywords):
            raise self.err(f"{fn.key}(*..., **...): у @inline аргументы перечисляются", node)
        if len(node.args) > len(fn.params):
            raise self.err(f"у {fn.key} {len(fn.params)} параметров", node)
        for k in node.keywords:
            if k.arg not in fn.params:
                raise self.err(f"у {fn.key} нет параметра {k.arg}", k.value)
        given = self.given_args(fn.params, node)
        if given is None:
            raise self.err(f"{fn.key}: аргумент задан дважды", node)
        for p, d in zip(fn.params, fn.defaults):
            if p not in given:
                if d is None:
                    raise self.err(f"{fn.key}: не передан обязательный аргумент {p}", node)
                given[p] = clone(d, node)
        return given

    def inline_call(self, node):
        """Раскрыть вызов -> (операции, выражение-результат или None). Выражение читается сразу после операций."""
        key = node.func.id
        fn = self.inlines[key].prepare()
        if key in self.inline_stack:
            raise self.err("@inline не может вызывать себя: " + " -> ".join(self.inline_stack + [key]), node)
        saved_pre, saved_calls = self.pre, self.calls
        self.pre, self.calls = [], 0
        ops: list = []
        names: dict = {}
        try:
            types = dict(zip(fn.params, self.fn_ptypes.get(key) or ()))
            anns = dict(zip(fn.params, fn.annotations))
            given = self.inline_args(fn, node)
            refs = {ast.dump(x) for p, x in given.items()  # их тело может изменить: f(x, x)
                    if isinstance(anns[p], ast.Name) and (anns[p].id == "var" or anns[p].id in self.classes)}
            for p, x in given.items():
                self.check_type(types.get(p), x, f"{key}({p})")
                alias = bool(refs) and any(isinstance(e, (ast.Name, ast.Subscript)) and ast.dump(e) in refs
                                           for e in walk(x))
                names[p] = self.inline_param(fn, p, x, anns[p], ops, alias)
            return self.inline_body(fn, node, names, ops)
        finally:
            self.pre, self.calls = saved_pre, saved_calls

    def inline_param(self, fn, p, x, ann, ops, alias=False):
        """Чем заменить параметр p: имя переменной или само выражение."""
        cls = ann.id if isinstance(ann, ast.Name) and ann.id in self.classes else None
        var = self.is_variable(x)
        if cls is not None and var:  # по ссылке: тело меняет саму переменную
            if self.type_of(x) is None:
                if isinstance(x, ast.Name):
                    self.obj_types[x.id] = cls
                else:
                    self.scope_types[x.value.id, x.slice.value] = cls
            return x
        if isinstance(ann, ast.Name) and ann.id == "var":
            if not var:
                raise self.err(f"{fn.key}({p}): нужна переменная", x)
            return x
        other = fn.owner.parsing != self.parsing and own_text(x)  # текст читается по правилам файла вызова
        c = self.static(x)
        if c is not None:
            if fn.owner.parsing != self.parsing:
                c = keep_parsing(c, self.parsing)
            v = self.fresh(fn, p)
            if cls is not None:
                c._cls = cls
            self.know(v, c)
            return v
        if var and isinstance(x, ast.Name) and self.scope_of(x.id) == "line" and p not in fn.stored \
                and not alias and not self.touched(fn, p):
            return x
        if fn.single and fn.used.get(p, 0) <= 1 and not alias and not other and self.pure(x):
            return x
        v = self.fresh(fn, p)
        if cls is not None:
            self.obj_types[v] = cls
        got = self.assign(name(v, x, ast.Store()), x, x)
        ops += self.pre + got
        self.pre = []
        return v

    def inline_body(self, fn, node, names, ops):
        local: dict = {}

        def pick(nm):
            if nm in names:
                return names[nm]
            if nm == "_":
                return None
            if nm not in fn.stored and (nm in BUILTIN or not nm.isidentifier() or nm in self.funcs
                                        or nm in self.procs or nm in self.classes or nm in self.inlines):
                return None
            if nm not in local:
                local[nm] = self.fresh(fn, nm)
            return local[nm]

        body = [_Rename(pick).visit(copy.deepcopy(s)) for s in fn.body]
        for s in body:
            for x in walk(s):
                if hasattr(x, "end_lineno"):  # границы текста указывают на файл функции, а не вызова
                    x.end_lineno = x.end_col_offset = None
        want = self.type_name(fn.fn.returns) if fn.fn.returns is not None else None
        if want is not None and want not in self.classes:
            for s in body:
                for x in walk(s):
                    if isinstance(x, ast.Return) and x.value is not None:
                        self.check_type(want, x.value, f"{fn.key}: return")
        o = fn.owner
        here = {"filename": o.filename, "src": "", "src_lines": [], "parsing": o.parsing}
        saved = {k: getattr(self, k) for k in here}
        for k, v in here.items():
            setattr(self, k, v)
        self.inline_stack.append(fn.key)
        res: list = []
        try:
            self.inline_block(fn, body, ops, res)
            v = self.inline_result(fn, res[0], ops, saved["parsing"]) if res else None
        finally:
            self.inline_stack.pop()
            for k, x in saved.items():
                setattr(self, k, x)
        return ops, None if v is None else clone(v, node)

    def inline_result(self, fn, v, ops, parsing):
        """Выражение return -> выражение, верное в месте вызова."""
        v = self.objectify(ast.copy_location(ast.Return(value=v), v)).value
        c = self.static(v)
        if c is not None and getattr(c, "_cls", None) is None and self.type_of(v) is not None:
            c._cls = self.type_of(v)
        texts = self.parsing != parsing and any(  # у файла вызова другой разбор текста
            isinstance(x, ast.JoinedStr) or isinstance(x, ast.Constant) and isinstance(x.value, str)
            for x in walk(c if c is not None else v))
        if c is not None and not texts:
            return c
        act = self.resolve_action(v) if isinstance(v, ast.Call) else None
        if not texts and (act is None or act.is_condition):
            return v
        t = self.fresh(fn, "result")  # действие с результатом: значение - в переменную
        ops += self.stmt(ast.copy_location(ast.Assign(targets=[name(t, v, ast.Store())], value=v), v))
        return name(t, v)

    def inline_block(self, fn, stmts, ops, res) -> bool:
        """Инструкции тела подряд; известное считается сейчас. res получает выражение return. True - был return."""
        for i, s in enumerate(stmts):
            if isinstance(s, ast.Pass) or is_docstring(s):
                continue
            if isinstance(s, ast.Return):
                if s.value is not None:
                    res.append(s.value)
                return True
            s = self.objectify(s)
            if isinstance(s, ast.If):
                c = self.known_test(s.test)
                if c is not None:
                    if self.inline_block(fn, s.body if c else s.orelse, ops, res):
                        return True
                    continue
            if returns([s]):
                self.inline_branches(fn, [s] + stmts[i + 1:], ops, res)
                return True
            if not self.known_step(s):
                self.emit_known(s, ops)
                ops += self.stmt(s)
        return False

    def inline_branches(self, fn, stmts, ops, res):
        """return в ветках условий: результат - в переменную, остаток тела - в ветку, которая продолжается."""
        valued = any(isinstance(x, ast.Return) and x.value is not None for s in stmts for x in walk(s))
        out = self.fresh(fn, "result") if valued else None

        def put(x, stop):
            b = [] if x.value is None else [ast.copy_location(
                ast.Assign(targets=[name(out, x, ast.Store())], value=x.value), x)]
            return b + ([ast.copy_location(ast.Break(), x)] if stop else [])

        def tail(ss):
            """Без прерывания; None, если return стоит в середине ветки, которая может продолжиться."""
            done = []
            for i, s in enumerate(ss):
                if isinstance(s, ast.Return):
                    return done + put(s, False)
                if not returns([s]):
                    done.append(s)
                    continue
                if not isinstance(s, ast.If):
                    return None
                a, b, rest = s.body, s.orelse, ss[i + 1:]
                if rest and not (ends(a) and ends(b)):
                    if ends(a):
                        b = b + rest
                    elif ends(b):
                        a = a + rest
                    else:
                        return None
                a, b = tail(a), tail(b)
                if a is None or b is None:
                    return None
                return done + [ast.copy_location(
                    ast.If(test=s.test, body=a or [ast.copy_location(ast.Pass(), s)], orelse=b), s)]
            return done

        def breaks(ss):
            done = []
            for s in ss:
                if isinstance(s, ast.Return):
                    return done + put(s, True)
                if returns([s]):
                    if not isinstance(s, (ast.If, ast.With)):
                        raise self.err(f"@inline {fn.key}: return внутри цикла - только в обычной функции", s)
                    s = copy.copy(s)
                    s.body = breaks(s.body)
                    if isinstance(s, ast.If):
                        s.orelse = breaks(s.orelse)
                done.append(s)
            return done

        body = tail(copy.deepcopy(stmts))
        if body is None:  # блок, который выполняется один раз и прерывается на return
            at = stmts[0]
            once = ast.copy_location(ast.Call(func=name("range", at), args=[const(1, at)], keywords=[]), at)
            body = [ast.copy_location(ast.For(target=name("_", at, ast.Store()), iter=once, body=breaks(stmts),
                                              orelse=[]), at)]
        for s in body:
            self.emit_known(s, ops)
            ops += self.stmt(s)
        if out is not None:
            res.append(name(out, stmts[0]))

    # ---------- известные значения локальных переменных ----------

    def known_step(self, s) -> bool:
        """Выполнить инструкцию при сборке, если значения известны. True - действий на сервере не нужно."""
        call = getattr(s, "value", None)
        act = self.resolve_action(call) if isinstance(call, ast.Call) else None
        if isinstance(s, ast.Assign) and len(s.targets) == 1:
            tg = s.targets[0]
        elif isinstance(s, (ast.AnnAssign, ast.AugAssign)):
            tg = s.target
        elif isinstance(s, ast.Expr) and act is not None:
            tg = getattr(call, "_self", None)
            if act.id == "set_variable_append_value" and call.args:
                tg = call.args[0]
        else:
            return False
        if not isinstance(tg, ast.Name) or tg.id not in self.taken:
            return False
        if isinstance(s, ast.AugAssign):
            new = self.static(ast.copy_location(ast.BinOp(left=name(tg.id, s), op=s.op, right=s.value), s))
        elif act is not None:
            new = self.known_action(act, call)
        elif call is None:
            return False
        else:
            if isinstance(s, ast.AnnAssign):
                if self.type_name(s.annotation) is None and not (
                        isinstance(s.annotation, ast.Name) and s.annotation.id in self.classes):
                    return False
                self.check_type(self.type_name(s.annotation), call, tg.id)
            new = self.static(call)
            cls = None if new is None else self.type_of(call) or self.object_class(call)
            if cls is not None:
                new._cls = cls
        if new is None:
            return False
        self.know(tg.id, new)
        return True

    def known_action(self, act, call):
        """Действие над известным предметом или списком -> новое значение или None."""
        ins = [a for a in act.args if a.id not in act.returns]
        if any(k.arg is None or act.arg(k.arg) is None for k in call.keywords):
            return None
        if act.id == "set_variable_append_value":
            src = self.static(call.args[0])
            vals = [self.static(x) for a in call.args[1:] for x in (a.elts if isinstance(a, ast.List) else [a])]
            if call.keywords or not isinstance(src, ast.List) or None in vals:
                return None
            return itemfold.append(src, vals, call)
        if act.id not in itemfold.ITEM or len(call.args) > len(ins):
            return None
        args = {a.id: x for a, x in zip(ins, call.args)}
        args.update({k.arg: k.value for k in call.keywords})
        vals = {k: self.static(v) for k, v in args.items()}
        return None if None in vals.values() else itemfold.apply(self, act, vals, call)

    def ref_args(self, call) -> list:
        """Аргументы вызова, которые он может изменить."""
        f = call.func
        args = list(enumerate(call.args)) + [(k.arg, k.value) for k in call.keywords]
        if isinstance(f, ast.Name):
            if f.id in ("action", "call") or f.id not in BUILTIN and f.id not in self.fn_refs \
                    and f.id not in self.classes:
                return [a for _, a in args]
            return [a for i, a in args if i in self.fn_refs.get(f.id, ())]
        act = self.resolve_action(call)
        if act is None:
            return []
        ins = [a for a in act.args if a.id not in act.returns]
        kinds = {**{i: a.type for i, a in enumerate(ins)}, **{a.id: a.type for a in act.args}}
        return [a for i, a in args if kinds.get(i) == "variable"]

    def written(self, s) -> set:
        """Имена переменных, которые инструкция может изменить: присваивание, метод, передача по ссылке."""
        out = set()

        def root(n):
            while isinstance(n, (ast.Subscript, ast.Attribute, ast.Starred)):
                n = n.value
            if isinstance(n, ast.Name):
                out.add(n.id)
        for x in walk(s):
            if isinstance(x, (ast.Name, ast.Subscript, ast.Attribute)) and not isinstance(x.ctx, ast.Load):
                root(x)
            elif isinstance(x, ast.Call):
                if getattr(x, "_self", None) is not None:  # s.set_item_name(...): результат - в саму s
                    root(x._self)
                if isinstance(x.func, ast.Attribute):
                    root(x.func.value)
                for a in self.ref_args(x):
                    root(a)
        return out

    def touched(self, fn, p) -> bool:
        """Тело может изменить параметр p через ссылку или метод."""
        return any(p in self.written(s) for s in fn.body)

    def emit_known(self, s, ops):
        """Перед инструкцией, которая меняет известную переменную, записать её значение на сервере."""
        for nm in sorted(x for x in self.written(s) if x in self.taken and x in self.consts):
            v = self.consts.pop(nm)
            self.params.add(nm)
            if isinstance(s, (ast.Assign, ast.AnnAssign)) and not any(
                    isinstance(x, ast.Name) and x.id == nm and isinstance(x.ctx, ast.Load) for x in walk(s)):
                continue  # x = ...: старое значение не нужно
            ops += self.assign(name(nm, s, ast.Store()), v, s)
            if self.object_class(v) is not None:
                self.obj_types[nm] = self.object_class(v)

    def is_variable(self, x) -> bool:
        if isinstance(x, ast.Name):
            return x.id.isidentifier() and not self.is_const_name(x) and x.id not in SCOPES and x.id != "_"
        return isinstance(x, ast.Subscript) and isinstance(x.value, ast.Name) and x.value.id in SCOPES \
            and isinstance(x.slice, ast.Constant)

    def pure(self, x) -> bool:
        """Выражение без действий и вызовов функций файла: его можно перенести в формулу."""
        return all(isinstance(n.func, ast.Name) and n.func.id in BUILTIN and n.func.id not in ("call", "action")
                   or self.game_value_id(n.func) is not None
                   for n in walk(x) if isinstance(n, ast.Call))

    def inline_value(self, node, as_var=False):
        """Вызов @inline внутри выражения: действия - в подготовку, результат - значение."""
        ops, v = self.inline_call(node)
        if v is None:
            raise self.err(f"{node.func.id}(...) ничего не возвращает", node)
        self.pre += ops
        fixed = self.static(v) is not None
        out = self.value(v)
        if as_var and out.get("type") != "variable" or self.calls > 1 and not fixed:
            t = self.tmp()
            self.pre.append(self.make_op("set_variable_value", [{"name": "variable", "value": t},
                                                                {"name": "value", "value": out}], None))
            return t
        return out


# ---------- начальные значения игровых переменных ----------

def init_types(comps):
    """Класс объекта и вид словаря - по начальному значению: boss = Boss(), stats = {}."""
    for c in comps:
        for t, v, s in c.inits:
            if not isinstance(t, ast.Name):
                continue
            if t.id in c.funcs or t.id in c.procs or t.id in c.classes or t.id in c.inlines or t.id in c.own_consts:
                raise c.err(f"{t.id}: имя уже занято функцией, классом или постоянной", s)
            known = c.global_obj.get(t.id)
            if known is not None and known not in c.classes:
                raise c.err(f"{t.id}: нет типа или класса {known}", s)
            cls = c.type_of(v) or c.object_class(v)
            if known is None and cls is not None:
                c.global_obj[t.id] = cls
            if isinstance(v, ast.Dict) or c.expr_type(v) == "map":
                c.soft_maps.add(t.id)


def add_inits(comps, handlers, pos):
    """Начальные значения - в начало первого обработчика world_start; если его нет - новая строка в конце."""
    ops, head = [], None
    for c in comps:
        if not c.inits:
            continue
        body = [ast.copy_location(ast.Assign(targets=[t], value=v), s) for t, v, s in c.inits]
        names = [t.id for t, _, _ in c.inits if isinstance(t, ast.Name)]
        if names:
            body.insert(0, ast.copy_location(ast.Global(names=names), body[0]))
        fn = ast.parse("def init(): pass").body[0]
        fn.body = body
        h = c.handler(fn, "event", "world_start", {}, pos)
        ops += h["operations"]
        head = head or h
    if not ops:
        return
    starts = [h for h in handlers if h["type"] == "event" and h["event"] == "world_start"]
    if starts:
        first = min(starts, key=lambda h: h["position"] if isinstance(h["position"], int) else 0)
        first["operations"] = ops + first["operations"]
    else:
        head["operations"] = ops
        handlers.append(head)


# ---------- постоянные после сбора всех файлов ----------

def resolve_all(comps, enums):
    """Вычислить постоянные и члены перечислений, когда известны классы и функции всех файлов."""
    owner = {f"{nm}@{c.filename}": (c, nm) for c in comps for nm in c.own_consts}
    raw = {k: c.consts[nm] for k, (c, nm) in owner.items()}
    for c in comps:
        c.consts.update(raw)
        c.consts.update({nm: raw[k] for nm, k in c.imported.items()})
    mixed = len({c.parsing for c in comps}) > 1
    done: dict[str, ast.AST] = {}
    active: list[str] = []

    def resolve(v, c, nm):
        def inner(x):  # имя другой постоянной или члена перечисления
            return isinstance(x, ast.Name) and ("@" in x.id or x.id[-2:] in ("[]", "{}")
                                                or x.id.split(".")[0] in enums)

        class Known(ast.NodeTransformer):
            def visit_Name(self, n):
                return clone(get(n.id), n) if inner(n) else n
        for x in walk(v):
            if inner(x):
                get(x.id)  # сначала - то, на что ссылается значение
        v = copy.deepcopy(v)
        if any(isinstance(x, (ast.Call, ast.Attribute)) for x in walk(v)):
            v = c.objectify(ast.copy_location(ast.Return(value=v), v)).value
            for x in walk(v):
                if c.is_inline(x):
                    raise c.err(f"{nm}: {x.func.id}(...) не вычисляется при сборке, остаются действия на сервере", x)
        cls = c.type_of(v) or c.object_class(v)
        r = c.static(v)
        if r is None or isinstance(v, (ast.BinOp, ast.UnaryOp, ast.Constant)):  # формула остаётся как написана
            r = Known().visit(v)
        if cls is not None:
            r._cls = cls
        return r

    def get(full):
        """Вычисленное значение по внутреннему имени."""
        if full in done:
            return done[full]
        if full[-2:] in ("[]", "{}"):
            info = enums[full[:-2]]
            ms = [clone(get(f"{info.name}.{m}")) for m in info.members]
            if full.endswith("[]"):
                v = ast.List(elts=ms, ctx=ast.Load())
            else:
                v = ast.Dict(keys=[const(k, None) for k in info.members], values=ms)
            v.lineno, v.col_offset = 1, 0
            done[full] = v
            return v
        if "@" in full:
            c, shown = owner[full]
            v = c.consts[shown]
        else:
            e, m = full.split(".", 1)
            c, shown = enums[e].owner, full
            v = c.with_consts(enums[e].members[m])
        if full in active:
            raise c.err(f"{shown} ссылается на себя", v)
        active.append(full)
        try:
            done[full] = resolve(v, c, shown)
        finally:
            active.pop()
        if mixed:
            done[full] = keep_parsing(done[full], c.parsing)
        for k in comps:  # дальше все файлы видят готовое значение
            k.consts[full] = clone(done[full])  # без границ текста: они верны только в своём файле
        return done[full]

    for k, (c, nm) in owner.items():
        v = get(k)
        want = c.const_types.get(nm)
        if want is None:
            continue
        if isinstance(want, ast.Name) and want.id in c.classes:
            if c.object_class(v) != want.id:
                raise c.err(f"{nm}: нужен {want.id}", want)
        elif c.type_name(want) is None:
            raise c.err(f"{nm}: нет типа {ast.unparse(want)}", want)
        else:
            c.check_type(c.type_name(want), v, nm)
    for e, info in enums.items():
        for k in [f"{e}.{m}" for m in info.members] + [e + "[]", e + "{}"]:
            get(k)
    for c in comps:
        for nm in c.taken:
            c.consts.pop(nm, None)
        c.taken = set()
        c.consts.update({k: clone(v) for k, v in done.items()})
        c.consts.update({nm: done[f"{nm}@{c.filename}"] for nm in c.own_consts})
        c.consts.update({nm: clone(done[k]) for nm, k in c.imported.items()})
