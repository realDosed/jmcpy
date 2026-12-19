"""Вычисления при сборке: @compile_time и постоянные, которым нужен Python.

```python
import math
from jmcpy import *

@compile_time
def ring(r, n):
    return [location(r * math.cos(2 * math.pi * i / n), 64, r * math.sin(2 * math.pi * i / n)) for i in range(n)]

SPAWNS: const = ring(20, 8)                          # посчитано при сборке
PRICES: const = {k: v * 2 for k, v in {"a": 1}.items()}
```

Это выполнение Python из файла, поэтому по умолчанию выключено: включается явно
(`compile_project(..., compile_time=True)`, `python -m jmcpy compile --compile-time`).
Переменная окружения JMCPY_COMPILE_TIME=0 (или false/no/off) запрещает его даже при явном включении.
Декомпиляция не выполняет ничего, если не попросить (`--trust-source`).
"""
from __future__ import annotations

import ast
import builtins
import math
import os
import traceback

from . import dsl

DECORATOR = "compile_time"
# функции формул jmcpy: при сборке Python их не считает (это формулы сервера), берите math.*
FORMULA_FUNCS = ("sqrt", "cbrt", "root", "ceil", "floor", "sin", "cos", "sinr", "cosr", "asin", "acos", "atan2",
                 "atanyx", "sign", "log", "ln", "clamp", "wrap")
MAX_INT = 2 ** 53  # числа сервера - double: целые больше этого теряют точность


def forbidden_by_env() -> bool:
    return os.environ.get("JMCPY_COMPILE_TIME", "1").strip().lower() in ("0", "false", "no", "off")


def allowed(requested: bool) -> bool:
    return bool(requested) and not forbidden_by_env()


def is_ct_def(s) -> bool:
    return isinstance(s, ast.FunctionDef) and any(
        isinstance(d, ast.Name) and d.id == DECORATOR for d in s.decorator_list)


def file_names(tree: ast.Module) -> set[str]:
    """Имена, которые компилятор понимает сам в этом файле: объявления, классы, функции JustMC."""
    out = set()
    for s in tree.body:
        if isinstance(s, ast.AnnAssign) and isinstance(s.target, ast.Name):
            out.add(s.target.id)
        elif isinstance(s, ast.ClassDef):
            out.add(s.name)
        elif isinstance(s, ast.FunctionDef) and not is_ct_def(s):
            out.add(s.name)
    return out


def uses(tree: ast.Module, names: set[str]) -> bool:
    """Нужно ли выполнение Python: @compile_time или постоянная-выражение не из jmcpy."""
    names = names | file_names(tree)
    return any(is_ct_def(s) for s in tree.body) or any(
        isinstance(s, ast.Assign) and needs_eval(s.value, names, set()) for s in tree.body)


def jmcpy_names() -> set[str]:
    """Имена jmcpy (значения, действия, enums, target ...)."""
    from . import api
    return {n for n in dir(api) if not n.startswith("_")} | set(dsl.__all__) | {"enums", "target", "value"}


def _literalish(n, jm: set[str], consts: set[str]) -> bool:
    if isinstance(n, ast.Constant):
        return True
    if isinstance(n, ast.Name):
        return n.id in consts or n.id in jm
    if isinstance(n, ast.Attribute):
        return _literalish(n.value, jm, consts)
    if isinstance(n, (ast.List, ast.Tuple)):
        return all(_literalish(x, jm, consts) for x in n.elts)
    if isinstance(n, ast.Dict):
        return all(k is not None and _literalish(k, jm, consts) for k in n.keys) and \
            all(_literalish(v, jm, consts) for v in n.values)
    if isinstance(n, ast.UnaryOp):
        return _literalish(n.operand, jm, consts)
    if isinstance(n, (ast.BinOp, ast.Compare, ast.BoolOp, ast.IfExp)):  # формулы - дело компилятора
        return all(_literalish(x, jm, consts) for x in ast.iter_child_nodes(n) if isinstance(x, ast.expr)) \
            and not any(isinstance(x, (ast.List, ast.Tuple, ast.Dict)) for x in ast.iter_child_nodes(n))
    if isinstance(n, ast.Call):
        return isinstance(n.func, (ast.Name, ast.Attribute)) and _literalish(n.func, jm, consts) and \
            all(_literalish(a, jm, consts) for a in n.args) and \
            all(_literalish(k.value, jm, consts) for k in n.keywords)
    if isinstance(n, ast.Subscript):
        return _literalish(n.value, jm, consts) and _literalish(n.slice, jm, consts)
    if isinstance(n, ast.JoinedStr):
        return True
    return False


def needs_eval(n, jm: set[str], consts: set[str]) -> bool:
    return not _literalish(n, jm, consts)


# ---------- значение Python -> выражение jmcpy ----------

def _call(name, args, kwargs, at, depth, keep_bool):
    return ast.Call(func=ast.Name(id=name, ctx=ast.Load()),
                    args=[to_ast(x, at, depth + 1, keep_bool) for x in args],
                    keywords=[ast.keyword(arg=k, value=to_ast(x, at, depth + 1, keep_bool))
                              for k, x in kwargs.items()])


def to_ast(v, at, depth=0, keep_bool=False):
    """Значение Python -> выражение jmcpy. keep_bool: внутри item(...) True/False - NBT byte, не 1/0."""
    if depth > 200:
        raise ValueError("слишком глубокая вложенность")
    if hasattr(v, "_jm_call"):  # byte(5), int_array([...]), empty_list("string") ...
        name, args = v._jm_call
        node = _call(name, args, {}, at, depth, keep_bool)
    elif isinstance(v, (dsl.array, dsl.map)):  # содержимое - каким оно стало, имя - из конструктора
        args, kwargs = getattr(v, "_jm_args", ((), {}))
        name = kwargs.get("name", args[1] if len(args) > 1 else None)
        inner = to_ast(list(v) if isinstance(v, dsl.array) else dict(v), at, depth + 1, keep_bool)
        node = ast.Call(func=ast.Name(id=type(v).__name__ if type(v) in (dsl.array, dsl.map) else
                                      ("array" if isinstance(v, dsl.array) else "map"), ctx=ast.Load()),
                        args=[inner], keywords=[ast.keyword(arg="name", value=to_ast(name, at, depth + 1))]
                        if name is not None else [])
    elif isinstance(v, dsl._Value) and hasattr(v, "_jm_args"):
        cls = type(v)
        while cls.__name__ not in dsl.__all__ and cls.__bases__:  # подкласс location -> location
            cls = cls.__bases__[0]
        args, kwargs = v._jm_args
        node = _call(cls.__name__, args, kwargs, at, depth, keep_bool or cls is dsl.item)
    elif isinstance(v, bool):
        node = ast.Constant(v if keep_bool else int(v))
    elif isinstance(v, (int, float)):
        if isinstance(v, int) and abs(v) > MAX_INT and not keep_bool:
            try:
                v = float(v)
            except OverflowError:
                raise ValueError(f"число {v} не записать (слишком большое)") from None
        if isinstance(v, float) and not math.isfinite(v):
            raise ValueError(f"число {v} не записать")
        node = ast.Constant(v) if v >= 0 else ast.UnaryOp(op=ast.USub(), operand=ast.Constant(-v))
    elif isinstance(v, str) or v is None:
        node = ast.Constant(str(v) if v is not None else None)
    elif isinstance(v, (list, tuple)):
        node = ast.List(elts=[to_ast(x, at, depth + 1, keep_bool) for x in v], ctx=ast.Load())
    elif isinstance(v, dict):
        node = ast.Dict(keys=[to_ast(k, at, depth + 1, keep_bool) for k in v],
                        values=[to_ast(x, at, depth + 1, keep_bool) for x in v.values()])
    else:
        raise ValueError(f"значение типа {type(v).__name__} не записать в мир")
    for x in ast.walk(node):
        ast.copy_location(x, at)
        x.end_lineno, x.end_col_offset = None, None
    return node


# ---------- выполнение ----------

def _where(e, filename) -> str:
    """Строка файла, где упал код (внутри @compile_time-функции)."""
    tb = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == filename]
    return f" (строка {tb[-1].lineno})" if tb else ""


def _formula_stub(name):
    def stub(*a, **k):
        raise TypeError(f"{name}() - функция формулы сервера, при сборке не считается: используйте math.{name}")
    return stub


RUNTIME_ONLY = ("player", "entity", "world", "variable", "select", "repeat", "controller", "code", "value",
                "line", "local", "game", "save")


def _jmcpy_obj(name):
    from . import api
    return getattr(api, name, None) if hasattr(api, name) else getattr(dsl, name, None)


class _RuntimeOnly:
    """Действия, игровые значения и переменные кода при сборке не вычислить: понятная ошибка вместо пустоты."""

    def __init__(self, name):
        self._name = name

    def _fail(self, *_a, **_k):
        raise TypeError(f"{self._name}: это выполняется на сервере, при сборке (@compile_time) недоступно")

    __call__ = __getitem__ = _fail

    def __getattr__(self, attr):
        if attr.startswith("__"):
            raise AttributeError(attr)
        self._fail()


def run(tree: ast.Module, filename: str, err) -> ast.Module:
    """Выполнить @compile_time и постоянные-выражения, подставить результаты. err(msg, node) -> исключение."""
    jm = jmcpy_names() | file_names(tree)
    ct = {s.name for s in tree.body if is_ct_def(s)}
    defs = {s.name for s in tree.body if isinstance(s, ast.FunctionDef) and not is_ct_def(s)}
    ns: dict = {"__name__": "__jmcpy_compile_time__", "__file__": filename}

    def guard_formulas():
        for f in FORMULA_FUNCS:
            if ns.get(f) is getattr(dsl, f, None):
                ns[f] = _formula_stub(f)
        # map и any из `from jmcpy import *` - типы jmcpy; в коде сборки это обычные функции Python
        for f in ("map", "any"):
            if ns.get(f) is getattr(dsl, f, None):
                ns[f] = getattr(builtins, f)
        # действия, игровые значения и переменные кода существуют только на сервере
        for f in RUNTIME_ONLY:
            obj = ns.get(f)
            if obj is not None and obj is _jmcpy_obj(f):
                ns[f] = _RuntimeOnly(f)

    def execute(stmt, what):
        try:
            code = compile(ast.Module(body=[stmt], type_ignores=[]), filename, "exec")
            exec(code, ns)  # noqa: S102 - выполнение включено явно (compile_time=True)
        except KeyboardInterrupt:
            raise
        except BaseException as e:  # код пользователя может бросить что угодно, и sys.exit тоже
            raise err(f"{what}: {type(e).__name__}: {e}{_where(e, filename)}", stmt)
        finally:
            guard_formulas()

    consts: set[str] = set()
    body = []
    for s in tree.body:
        if isinstance(s, (ast.Import, ast.ImportFrom)):
            if not getattr(s, "level", 0):  # from .shop import ... - файл проекта, его выполнять нельзя
                execute(s, "импорт")
            body.append(s)
            continue
        if is_ct_def(s):
            execute(s, f"@compile_time {s.name}")
            continue  # в мир не попадает
        if isinstance(s, ast.Assign) and len(s.targets) == 1 and isinstance(s.targets[0], ast.Name):
            name = s.targets[0].id
            uses_ct = _calls(s.value, ct)
            if uses_ct or needs_eval(s.value, jm, consts):
                try:
                    execute(s, f"постоянная {name}")
                    s = ast.copy_location(ast.Assign(targets=s.targets, value=to_ast(ns[name], s.value)), s)
                except Exception as e:
                    if uses_ct:
                        if isinstance(e, ValueError):
                            raise err(f"постоянная {name}: {e}", s)
                        raise
                    # без @compile_time: выражение, которое понимает компилятор (x: game, класс, ...) - как было
                    ns.pop(name, None)
            else:
                try:  # простая постоянная: тоже в пространство имён, чтобы её видели функции
                    exec(compile(ast.Module(body=[s], type_ignores=[]), filename, "exec"), ns)
                except KeyboardInterrupt:
                    raise
                except BaseException:
                    pass
                finally:
                    guard_formulas()
            consts.add(name)
            body.append(s)
            continue
        body.append(s)
    tree.body = body
    if ct:
        _Calls(ct, ns, filename, err, jm, defs).visit(tree)
    ast.fix_missing_locations(tree)
    return tree


def _calls(n, ct) -> bool:
    return any(isinstance(x, ast.Call) and isinstance(x.func, ast.Name) and x.func.id in ct for x in ast.walk(n))


def _bound_inside(n) -> set[str]:
    """Имена, связанные внутри самого выражения: [i for i in ...], lambda t: ..."""
    out = set()
    for x in ast.walk(n):
        if isinstance(x, ast.comprehension):
            out |= {y.id for y in ast.walk(x.target) if isinstance(y, ast.Name)}
        elif isinstance(x, ast.Lambda):
            out |= {a.arg for a in x.args.args + x.args.kwonlyargs + x.args.posonlyargs}
            if x.args.vararg:
                out.add(x.args.vararg.arg)
            if x.args.kwarg:
                out.add(x.args.kwarg.arg)
    return out


def _locals_of(fn) -> set[str]:
    a = fn.args
    out = {x.arg for x in a.args + a.kwonlyargs + a.posonlyargs}
    for x in ast.walk(fn):
        if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store):
            out.add(x.id)
    return out


class _Calls(ast.NodeTransformer):
    """ring(5, 4) в обработчиках -> готовое значение (аргументы - только постоянные)."""

    def __init__(self, ct, ns, filename, err, jm, defs):
        self.ct, self.ns, self.filename, self.err, self.jm, self.defs = ct, ns, filename, err, jm, defs
        self.scopes: list[set[str]] = [set()]

    def visit_FunctionDef(self, n):
        self.scopes.append(_locals_of(n))
        try:
            return self.generic_visit(n)
        finally:
            self.scopes.pop()

    def visit_Call(self, n):
        inner = _calls(n, self.ct)
        self.generic_visit(n)
        if not inner and not (isinstance(n.func, ast.Name) and n.func.id in self.ct):
            return n
        # f(*kit(1)): готовый список раскладывается в аргументы (только рядом с @compile_time)
        args = []
        for a in n.args:
            if isinstance(a, ast.Starred) and isinstance(a.value, (ast.List, ast.Tuple)):
                args.extend(a.value.elts)
            else:
                args.append(a)
        n.args = args
        if not isinstance(n.func, ast.Name):
            return n
        f = n.func.id
        # len(ring(1, 3)), sum(...), max(...) - встроенная функция Python от результата @compile_time
        builtin = inner and f not in self.jm and f not in self.defs and f not in self.scopes[-1] \
            and hasattr(builtins, f) and f not in self.ns
        if f not in self.ct and not builtin:
            return n
        local, bound = self.scopes[-1], _bound_inside(n)
        for x in ast.walk(n):
            if not isinstance(x, ast.Name) or x.id in bound or x is n.func:
                continue
            if x.id in local or (x.id not in self.ns and not hasattr(builtins, x.id)):
                if builtin:  # min(n(), y), range(n()): внутренние вызовы уже посчитаны, остальное - коду
                    return n
                raise self.err(f"{f}(...): при сборке известны только постоянные, а {x.id} - "
                               f"переменная кода", x)
        try:
            v = eval(compile(ast.Expression(body=n), self.filename, "eval"), self.ns)  # noqa: S307
        except KeyboardInterrupt:
            raise
        except BaseException as e:
            if builtin:
                return n
            raise self.err(f"{f}(...): {type(e).__name__}: {e}{_where(e, self.filename)}", n)
        try:
            return to_ast(v, n)
        except ValueError as e:
            if builtin:  # range, enumerate и т.п. не значение: оставить вызов коду
                return n
            raise self.err(f"{f}(...): {e}", n)
