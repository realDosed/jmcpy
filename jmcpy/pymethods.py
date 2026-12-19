"""Привычные методы Python у списков, словарей и текста: l.append(5), m.get("k", 0), s.startswith("a"), del m["k"].

Каждый - запись одного действия variable.*: переписывается в его вызов до сборки инструкции.
"""
from __future__ import annotations

import ast
import re

# тип для isinstance(x, ...) -> вариант действия
TYPES = {"map": "MAP", "dict": "MAP", "list": "ARRAY", "array": "ARRAY", "str": "TEXT", "text": "TEXT",
         "int": "NUMBER", "float": "NUMBER", "number": "NUMBER", "location": "LOCATION", "item": "ITEM",
         "sound": "SOUND", "vector": "VECTOR", "potion": "POTION", "particle": "PARTICLE"}

# метод -> (действие, сколько аргументов от и до, постоянные аргументы)
VALUES = {
    "keys": ("get_map_keys", 0, 0, {}), "values": ("get_map_values", 0, 0, {}),
    "index": ("get_list_index_of_value", 1, 1, {}), "find": ("get_index_of_subtext", 1, 2, {}),
    "split": ("split_text", 1, 1, {}), "replace": ("replace_text", 2, 2, {}), "strip": ("strip_text", 0, 0, {}),
    "upper": ("text_case", 0, 0, {"case_type": "UPPER"}), "lower": ("text_case", 0, 0, {"case_type": "LOWER"}),
    "title": ("text_case", 0, 0, {"case_type": "PROPER"}),
}
CHECKS = {"startswith": "text_starts_with", "endswith": "text_ends_with"}
# меняют саму переменную
CHANGES = {"extend": ("append_list", 1, 1), "insert": ("insert_list_value", 2, 2), "update": ("append_map", 1, 1),
           "remove": ("remove_list_value", 1, 1), "reverse": ("reverse_list", 0, 0)}
STATEMENTS = {*CHANGES, "append", "clear", "sort", "pop"}
METHODS = {*VALUES, *CHECKS, *STATEMENTS, "get", "join", "copy"}

USED = re.compile(r"\.(?:" + "|".join(sorted(METHODS)) + r")\(|\bdel\b|\bisinstance\b")


def _name(x, at):
    return ast.copy_location(ast.Name(id=x, ctx=ast.Load()), at)


def _lst(xs, at):
    return ast.copy_location(ast.List(elts=xs, ctx=ast.Load()), at)


def _act(method, args, at, **kw):
    """variable.метод(args, kw)"""
    return ast.copy_location(ast.Call(
        func=ast.copy_location(ast.Attribute(value=_name("variable", at), attr=method, ctx=ast.Load()), at), args=args,
        keywords=[ast.keyword(arg=k, value=ast.copy_location(ast.Constant(v), at)) for k, v in kw.items()]), at)


def _store(node):
    """Та же переменная слева от =."""
    if isinstance(node, ast.Name):
        return ast.copy_location(ast.Name(id=node.id, ctx=ast.Store()), node)
    return ast.copy_location(ast.Subscript(value=node.value, slice=node.slice, ctx=ast.Store()), node)


class _Methods(ast.NodeTransformer):
    def __init__(self, comp):
        self.comp = comp

    def is_method(self, n) -> bool:
        return isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in METHODS \
            and self.comp.py_receiver(n.func.value)

    def args(self, n, lo, hi):
        if n.keywords or any(isinstance(a, ast.Starred) for a in n.args) or not lo <= len(n.args) <= hi:
            want = str(lo) if lo == hi else f"{lo}-{hi}"
            raise self.comp.err(f"{n.func.attr}(...): аргументов нужно {want}, без имён", n)
        return n.args

    def visit_Compare(self, n):
        for i, x in enumerate(n.comparators):  # k in m.keys() - "есть ключ", без списка ключей
            if isinstance(n.ops[i], (ast.In, ast.NotIn)) and self.is_method(x) and x.func.attr == "keys":
                x.func.value = self.visit(x.func.value)
            else:
                n.comparators[i] = self.visit(x)
        n.left = self.visit(n.left)
        return n

    def visit_Call(self, n):
        if isinstance(n.func, ast.Name) and n.func.id == "isinstance" and self.comp.free_name("isinstance"):
            return self.isinstance(n)
        if not self.is_method(n):
            return self.generic_visit(n)
        meth = n.func.attr
        n = self.generic_visit(n)
        base = n.func.value
        if meth == "get":
            key, *dflt = self.args(n, 1, 2)
            call = _act("get_map_value", [base, _lst([key], n), *dflt], n)
            call._one = True  # результат - список из одной переменной, как у x = m["k"]
            return call
        if meth == "join":
            return _act("join_text", [self.args(n, 1, 1)[0], base], n)
        if meth == "copy":
            self.args(n, 0, 0)
            return base
        if meth in VALUES:
            act, lo, hi, kw = VALUES[meth]
            return _act(act, [base, *self.args(n, lo, hi)], n, **kw)
        if meth in CHECKS:
            x = self.args(n, 1, 1)[0]
            return _act(CHECKS[meth], [base, x if isinstance(x, ast.List) else
                                       _lst(list(x.elts) if isinstance(x, ast.Tuple) else [x], n)], n)
        raise self.comp.err(f"{ast.unparse(n)}: этот метод меняет переменную и пишется отдельной строкой"
                            + (" или как x = l.pop(...)" if meth == "pop" else ""), n)

    def isinstance(self, n):
        if len(n.args) != 2 or n.keywords:
            raise self.comp.err("isinstance(значение, тип)", n)
        ts = n.args[1].elts if isinstance(n.args[1], ast.Tuple) else [n.args[1]]
        names = {TYPES.get(t.id) if isinstance(t, ast.Name) else None for t in ts}
        if len(names) != 1 or None in names:
            raise self.comp.err(f"isinstance: один тип из {', '.join(TYPES)}", n)
        return _act("is_type", [self.visit(n.args[0])], n, variable_type=names.pop())

    def change(self, n, s, target=None):
        """l.append(5), x = l.pop(0) - инструкция с изменением переменной."""
        comp, meth = self.comp, n.func.attr
        n.func.value = self.visit(n.func.value)
        n.args = [self.visit(a) for a in n.args]
        base = n.func.value
        if not isinstance(base, (ast.Name, ast.Subscript)) or comp.is_const_name(base):
            raise comp.err(f"{ast.unparse(n)}: {meth}() меняет переменную, а здесь готовое значение", n)

        def put(value):
            return ast.copy_location(ast.Assign(targets=[_store(base)], value=value), s)

        if comp.is_item(base):  # m["k"].append(5): элемент берётся, меняется и записывается обратно
            raise comp.err(f"{ast.unparse(n)}: сначала возьмите элемент в переменную, измените и запишите обратно", n)
        if meth == "append":
            return ast.copy_location(ast.Expr(_act("append_value", [base, _lst(self.args(n, 1, 1), n)], n)), s)
        if meth in CHANGES:
            act, lo, hi = CHANGES[meth]
            return put(_act(act, [base, *self.args(n, lo, hi)], n))
        if meth == "sort":
            rev = [k for k in n.keywords if k.arg == "reverse" and isinstance(k.value, ast.Constant)]
            if n.args or len(rev) != len(n.keywords):
                raise comp.err("l.sort() или l.sort(reverse=True)", n)
            down = bool(rev and rev[0].value.value)
            return put(_act("sort_any_list", [base], n, sort_mode="DESCENDING" if down else "ASCENDING"))
        if meth == "clear":
            self.args(n, 0, 0)
            kind = self.kind(base, n)
            return put(_lst([], n) if kind == "array" else ast.copy_location(ast.Dict(keys=[], values=[]), n))
        args = self.args(n, 0, 1)
        if not args:
            args = [ast.copy_location(ast.BinOp(left=ast.Call(func=_name("len", n), args=[base], keywords=[]),
                                                op=ast.Sub(), right=ast.Constant(1)), n)]
            ast.fix_missing_locations(args[0])
        return self.drop(base, args[0], s, n, target, bool(n.args))

    def drop(self, base, key, s, at, target=None, known=True):
        """Убрать элемент: l.pop(i), m.pop(k), del x[k]; target - куда положить убранное."""
        kind = self.kind(base, at, key) if known else "array"
        act = "remove_list_value_at_index" if kind == "array" else "remove_map_entry"
        left = ast.copy_location(ast.Tuple(elts=[target or ast.copy_location(ast.Name("_", ast.Store()), at),
                                                 _store(base)], ctx=ast.Store()), at)
        return ast.copy_location(ast.Assign(targets=[left], value=_act(act, [base, key], at)), s)

    def kind(self, base, at, key=None) -> str:
        t = self.comp.collection(base)
        if t is None and key is not None:
            kt = self.comp.expr_type(key)
            t = {"text": "map", "number": "array"}.get(kt) if kt else None
        if t is None:
            x = ast.unparse(base)
            raise self.comp.err(f"{x} - список или словарь? Объявите тип: `{x}: game[list]`, `{x}: map` у параметра "
                                f"или {x} = {{}} вверху файла", at)
        return t


def rewrite(comp, s):
    """Инструкция с методами Python -> инструкция с действиями."""
    t = _Methods(comp)
    if isinstance(s, ast.Delete):
        out = []
        for x in s.targets:
            if not comp.is_item(x) or comp.is_item(x.value) or isinstance(x.slice, (ast.Slice, ast.Tuple)):
                raise comp.err('del: один элемент переменной, del m["ключ"] или del l[0]', s)
            out.append(t.drop(x.value, t.visit(x.slice), s, x))
        if len(out) != 1:
            raise comp.err("del: один элемент за раз", s)
        return out[0]
    if isinstance(s, ast.Expr) and t.is_method(s.value) and s.value.func.attr in STATEMENTS:
        return t.change(s.value, s)
    if isinstance(s, ast.Assign) and len(s.targets) == 1 and t.is_method(s.value) and s.value.func.attr == "pop":
        return t.change(s.value, s, s.targets[0])
    for name, v in ast.iter_fields(s):
        if name == "iter" and t.is_method(v) and v.func.attr in ("keys", "values"):
            v.func.value = t.visit(v.func.value)  # for k in m.keys() - цикл по словарю
        elif isinstance(v, ast.expr):
            setattr(s, name, t.visit(v))
        elif isinstance(v, list) and v and all(isinstance(x, (ast.expr, ast.withitem)) for x in v):
            setattr(s, name, [t.visit(x) for x in v])
    return s
