"""Обход дерева ast. Порядок - как у ast.walk (в ширину), но в несколько раз быстрее: поля без узлов
(имена, ctx, значения постоянных) пропускаются, а список полей класса считается один раз."""
from __future__ import annotations

import ast
from decimal import Decimal

_NO_NODES = {"id", "attr", "arg", "ctx", "op", "ops", "kind", "type_comment", "level", "module", "is_async", "simple"}


class _Fields(dict):
    def __missing__(self, cls):
        out = self[cls] = () if cls is ast.Constant else tuple(f for f in cls._fields if f not in _NO_NODES)
        return out


FIELDS = _Fields()


def walk(node):
    """Все узлы дерева, кроме ctx и операторов (ast.Load, ast.Add, ...). Дети запоминаются до выдачи узла,
    поэтому узел можно менять: в подставленное обход не зайдёт."""
    todo = [node]
    for n in todo:  # список растёт по ходу обхода
        for f in FIELDS[n.__class__]:
            v = getattr(n, f, None)
            if v.__class__ is list:
                todo += [x for x in v if isinstance(x, ast.AST)]
            elif isinstance(v, ast.AST):
                todo.append(v)
        yield n


def num_text(v) -> str:
    """Число внутри текста: 5.0 -> 5, 1e-05 -> 0.00001."""
    if isinstance(v, int):
        return str(int(v))
    if v.is_integer():
        return str(int(v))
    s = repr(v)
    return format(Decimal(s), "f") if "e" in s else s
