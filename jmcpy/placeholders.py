"""Плейсхолдеры JustMC в строках: разбор как на сервере, формулы %math, вывод в f-строки Python.

Как их понимает сервер (по наблюдаемому поведению и документации плейсхолдеров):
- %var( %var_local( %var_save( %var_line( и так же %length, %index, %entry; %val(: аргумент - до первой `)`,
  вложенные плейсхолдеры раскрываются раньше. Закрывающего `%` нет: `%var(x)%` - значение и знак `%`.
- %math(...): скобки считаются, внутри - формула; имя без скобок - переменная, ищется line -> local -> game -> save.
"""
from __future__ import annotations

import ast
import re
from dataclasses import dataclass, field

# простые плейсхолдеры: внутри формулы они - значения, в тексте - обычный текст
SIMPLE = [
    "%player%", "%player_uuid%", "%entity%", "%entity_uuid%", "%victim%", "%victim_uuid%", "%damager%",
    "%damager_uuid%", "%shooter%", "%shooter_uuid%", "%killer%", "%killer_uuid%", "%selected%", "%selected_uuid%",
    "%display_name%", "%uuid%", "\\n", "%space%", "%empty%", "%player_amount%", "%entity_count%", "%entity_amount%",
    "%global_online%", "%online%", "%time%", "%worlds%", "%damage%", "%random%", "%random_uuid%",
]
SCOPE_SUFFIX = {"game": "", "local": "_local", "save": "_save", "line": "_line"}
VAR_KINDS = ("var", "length", "index", "entry")
FUNCS: dict[str, tuple[str, str | None]] = {"%val(": ("val", None)}
for _k in VAR_KINDS:
    for _s, _suf in SCOPE_SUFFIX.items():
        FUNCS[f"%{_k}{_suf}("] = (_k, _s)
MATH = "%math("
_PREFIXES = sorted([*FUNCS, MATH, *SIMPLE], key=len, reverse=True)

MATH_FUNCS = {"abs", "sqrt", "cbrt", "root", "ceil", "floor", "sin", "cos", "sinr", "cosr", "asin", "acos", "atan2",
              "atanyx", "sign", "round", "pow", "min", "max", "log", "ln", "clamp", "wrap"}
MATH_CONSTS = {"PI", "E"}


@dataclass
class Simple:
    text: str


@dataclass
class Ph:
    kind: str           # var | length | index | entry | val
    scope: str | None   # game | local | save | line (у val - None)
    arg: list = field(default_factory=list)

    def prefix(self) -> str:
        return "%val(" if self.kind == "val" else f"%{self.kind}{SCOPE_SUFFIX[self.scope]}("


@dataclass
class Math:
    arg: list
    _tree: object = None
    _parsed: bool = False

    def tree(self):
        if not self._parsed:
            self._parsed = True
            try:
                self._tree = parse_math(self.arg)
            except (MathError, RecursionError):
                self._tree = None
        return self._tree


# ---------- разбор строки ----------

def _match(s: str, i: int):
    if s[i] not in "%\\":
        return None
    for p in _PREFIXES:
        if s.startswith(p, i):
            return p
    return None


def parse_text(s: str) -> list:
    try:
        segs, _, _ = _parse(s, 0, None)
    except RecursionError:  # слишком глубокая вложенность: оставить текстом
        return [s] if s else []
    return segs


def _parse(s: str, i: int, mode, memo=None):
    """mode None - до конца строки; "arg" - до `)`; "math" - до парной `)`. -> (сегменты, индекс после, закрыто).
    memo: результаты по (позиция, режим) - без него строка из незакрытых `%var(` разбиралась бы экспоненциально."""
    if memo is None:
        memo = {}
    key = (i, mode)
    if key in memo:
        return memo[key]
    r = _parse_at(s, i, mode, memo)
    memo[key] = r
    return r


def _parse_at(s: str, i: int, mode, memo):
    out: list = []
    buf: list[str] = []
    depth = 0

    def flush():
        if buf:
            out.append("".join(buf))
            buf.clear()

    n = len(s)
    while i < n:
        c = s[i]
        p = _match(s, i)
        if p is not None:
            if p in FUNCS or p == MATH:
                inner, j, closed = _parse(s, i + len(p), "math" if p == MATH else "arg", memo)
                if closed:
                    flush()
                    if p == MATH:
                        out.append(Math(inner))
                    else:
                        kind, scope = FUNCS[p]
                        out.append(Ph(kind, scope, inner))
                    i = j
                    continue
                # нет закрывающей скобки: сервер оставляет начало как текст
                buf.append(p)
                i += len(p)
                continue
            flush()
            out.append(Simple(p))
            i += len(p)
            continue
        if mode is not None and c == ")":
            if mode == "math" and depth > 0:
                depth -= 1
            else:
                flush()
                return out, i + 1, True
        elif mode == "math" and c == "(":
            depth += 1
        buf.append(c)
        i += 1
    flush()
    return out, i, mode is None


def to_text(segs, canon=False) -> str:
    out = []
    for x in segs:
        if isinstance(x, str):
            out.append(x)
        elif isinstance(x, Simple):
            out.append(x.text)
        elif isinstance(x, Ph):
            out.append(x.prefix() + to_text(x.arg, canon) + ")")
        elif isinstance(x, Math):
            t = x.tree() if canon else None
            out.append(MATH + (math_text(t, canon) if t is not None else to_text(x.arg, canon)) + ")")
    return "".join(out)


def canon(s):
    """Строка с формулами %math в едином виде (пробелы и лишние скобки не меняют результат)."""
    if not isinstance(s, str) or ("%math(" not in s):
        return s
    return to_text(parse_text(s), canon=True)


def has_placeholders(segs) -> bool:
    return any(isinstance(x, (Ph, Math)) for x in segs)


# ---------- формулы ----------

class MathError(Exception):
    pass


_OPS = ["//", "<<", ">>>", ">>", "<=", ">=", "==", "!=", "&&", "||",
        "+", "-", "*", "/", "%", "^", "(", ")", ",", "<", ">", "&", "|", "!", "~", "?", ":"]
_OPS.sort(key=len, reverse=True)
_NUM_RE = re.compile(r"0[xX][0-9a-fA-F]*|0[oO][0-8]*|0[bB][01]*|\d+(\.\d*)?([eE][+-]?\d+)?")


def _ident_start(c):
    return c.isalpha() or c in "_$"


def _ident_part(c):
    return c.isalnum() or c in "_$"


def _tokens(segs):
    toks = []
    for k, x in enumerate(segs):
        if not isinstance(x, str):
            # плейсхолдер - целое значение; рядом с буквой/цифрой текст склеился бы
            prev = segs[k - 1] if k else None
            nxt = segs[k + 1] if k + 1 < len(segs) else None
            if (isinstance(prev, str) and prev and (_ident_part(prev[-1]) or prev[-1] == ".")) or \
                    (isinstance(nxt, str) and nxt and (_ident_part(nxt[0]) or nxt[0] == ".")) or \
                    (prev is not None and not isinstance(prev, str)) or isinstance(x, Simple) and x.text == "\\n":
                raise MathError("плейсхолдер склеен с текстом")
            toks.append(("ph", x))
            continue
        i, n = 0, len(x)
        while i < n:
            c = x[i]
            if c.isspace():
                i += 1
                continue
            if c.isdigit():
                m = _NUM_RE.match(x, i)
                if not m or m.end() == i:
                    raise MathError("число")
                toks.append(("num", m.group()))
                i = m.end()
                continue
            if _ident_start(c):
                j = i + 1
                while j < n and _ident_part(x[j]):
                    j += 1
                toks.append(("id", x[i:j]))
                i = j
                continue
            for op in _OPS:
                if x.startswith(op, i):
                    if op == "=":
                        raise MathError("=")
                    toks.append(("op", op))
                    i += len(op)
                    break
            else:
                raise MathError(f"символ {c!r}")
    return toks


class _P:
    def __init__(self, toks):
        self.t = toks
        self.i = 0

    def peek(self, op=None):
        if self.i >= len(self.t):
            return None
        tk = self.t[self.i]
        if op is None:
            return tk
        return tk if tk == ("op", op) else None

    def eat(self, op=None):
        tk = self.peek(op)
        if tk is None:
            raise MathError(f"ожидалось {op}")
        self.i += 1
        return tk

    def parse(self):
        r = self.op13()
        if self.i != len(self.t):
            raise MathError("лишнее")
        return r

    def op0(self):
        tk = self.peek()
        if tk is None:
            raise MathError("конец")
        if tk[0] == "num":
            self.i += 1
            return ("num", tk[1])
        if tk[0] == "ph":
            self.i += 1
            return ("ph", tk[1])
        if tk[0] == "id":
            self.i += 1
            if self.peek("("):
                self.i += 1
                args = []
                while len(args) < 5:
                    if self.peek(")"):
                        break
                    args.append(self.op13())
                    if self.peek(")"):
                        break
                    self.eat(",")
                self.eat(")")
                return ("call", tk[1], args)
            return ("id", tk[1])
        if tk == ("op", "("):
            self.i += 1
            r = self.op13()
            self.eat(")")
            return r
        raise MathError(f"неожиданно {tk}")

    def op1(self):
        a = self.op0()
        if self.peek("^"):
            self.i += 1
            return ("bin", "^", a, self.op1())
        return a

    def op2(self):
        for o in ("+", "-", "!", "~"):
            if self.peek(o):
                self.i += 1
                return ("un", o, self.op2())
        return self.op1()

    def left(self, sub, ops):
        r = sub()
        while True:
            tk = self.peek()
            if tk and tk[0] == "op" and tk[1] in ops:
                self.i += 1
                r = ("bin", tk[1], r, sub())
            else:
                return r

    def single(self, sub, ops):
        r = sub()
        tk = self.peek()
        if tk and tk[0] == "op" and tk[1] in ops:
            self.i += 1
            return ("bin", tk[1], r, sub())
        return r

    def op3(self): return self.left(self.op2, ("*", "/", "//", "%"))
    def op4(self): return self.left(self.op3, ("+", "-"))
    def op5(self): return self.left(self.op4, ("<<", ">>", ">>>"))
    def op6(self): return self.single(self.op5, ("<", "<=", ">", ">="))
    def op7(self): return self.single(self.op6, ("==", "!="))
    def op8(self): return self.left(self.op7, ("&",))
    def op9(self): return self.left(self.op8, ("~",))
    def op10(self): return self.left(self.op9, ("|",))
    def op11(self): return self.left(self.op10, ("&&",))
    def op12(self): return self.left(self.op11, ("||",))

    def op13(self):
        a = self.op12()
        if self.peek("?"):
            self.i += 1
            b = self.op12()
            self.eat(":")
            c = self.op12()
            return ("cond", a, b, c)
        return a


def parse_math(segs):
    return _P(_tokens(segs)).parse()


# приоритеты сервера (больше - сильнее)
_SP = {"^": 90, "*": 70, "/": 70, "//": 70, "%": 70, "+": 60, "-": 60, "<<": 50, ">>": 50, ">>>": 50,
       "<": 40, "<=": 40, ">": 40, ">=": 40, "==": 35, "!=": 35, "&": 30, "~": 25, "|": 20, "&&": 15, "||": 10}
_NONASSOC = {"<", "<=", ">", ">=", "==", "!="}


def _sprec(t):
    k = t[0]
    if k == "bin":
        return _SP[t[1]]
    if k == "un":
        return 80
    if k == "cond":
        return 5
    return 100


def math_text(t, canon=True) -> str:
    """Дерево -> формула сервера без пробелов и лишних скобок."""
    def r(t, need):
        s = body(t)
        return f"({s})" if _sprec(t) < need else s

    def body(t):
        k = t[0]
        if k == "num" or k == "id":
            return t[1]
        if k == "ph":
            return to_text([t[1]], canon)
        if k == "call":
            return f"{t[1]}({','.join(r(a, 0) for a in t[2])})"
        if k == "un":
            return t[1] + r(t[2], 80)
        if k == "cond":
            return f"{r(t[1], 10)}?{r(t[2], 10)}:{r(t[3], 10)}"
        op, a, b = t[1], t[2], t[3]
        if op == "^":
            return f"{r(a, 100)}^{r(b, 90)}"
        p = _SP[op]
        return f"{r(a, p + 1 if op in _NONASSOC else p)}{op}{r(b, p + 1)}"

    return r(t, 0)


# ---------- вывод в Python ----------

_PY_BIN = {"^": "**", "*": "*", "/": "/", "//": "//", "%": "%", "+": "+", "-": "-", "<<": "<<", ">>": ">>",
           "<": "<", "<=": "<=", ">": ">", ">=": ">=", "==": "==", "!=": "!=", "&": "&", "~": "^", "|": "|",
           "&&": "and", "||": "or"}
_PP = {"**": 90, "*": 70, "/": 70, "//": 70, "%": 70, "+": 60, "-": 60, "<<": 50, ">>": 50, "&": 45, "^": 40,
       "|": 35, "<": 30, "<=": 30, ">": 30, ">=": 30, "==": 30, "!=": 30, "and": 20, "or": 15}


def _pprec(t):
    k = t[0]
    if k == "bin":
        return _PP[_PY_BIN[t[1]]]
    if k == "un":
        return 25 if t[1] == "!" else 80
    if k == "cond":
        return 10
    return 100


def _py_number(s: str) -> bool:
    try:
        node = ast.parse(s, mode="eval").body
    except SyntaxError:
        return False
    return isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and "_" not in s


class PyRender:
    """Сегменты/формулы -> код Python. Возвращает None, если точно записать нельзя.

    var_ref(scope, name_code_or_None, name_text) -> код переменной; value_ref(id, select) -> код значения;
    name_ok(name) -> можно ли голое имя в формуле.
    """

    def __init__(self, var_ref, value_ref, name_ok):
        self.var_ref = var_ref
        self.value_ref = value_ref
        self.name_ok = name_ok

    # строка Python: обычная или f-строка
    def string(self, segs) -> str | None:
        if not has_placeholders(segs):
            return None
        parts = []
        any_code = False
        for x in segs:
            code = self.ph(x, top=True) if isinstance(x, (Ph, Math)) else None
            if code is None:
                parts.append(_lit_part(to_text([x])))
            else:
                parts.append("{" + code + "}")
                any_code = True
        return "f'" + "".join(parts) + "'" if any_code else None

    def str_lit(self, s: str) -> str:
        """Литерал строки: f-строка, если в ней есть что записать выражением."""
        r = self.string(parse_text(s))
        return r if r is not None else repr(s)

    def name_code(self, segs):
        """Имя переменной из сегментов -> литерал строки."""
        txt = to_text(segs)
        if has_placeholders(segs):
            r = self.string(segs)
            if r is not None:
                return r
        return repr(txt)

    def ref(self, x: Ph):
        plain = all(isinstance(s, (str, Simple)) for s in x.arg)
        return self.var_ref(x.scope, None if plain else self.name_code(x.arg), to_text(x.arg))

    def ph(self, x, top=False):
        if isinstance(x, Math):
            t = x.tree()
            if t is None or (top and t[0] in ("id", "ph", "num")):
                return None  # {x} и {game['x']} означают %var, а не %math
            return self.expr(t, 0)
        if isinstance(x, Simple):
            name = x.text.strip("%")
            return f"placeholder.{name}" if name.isidentifier() and x.text.startswith("%") else None
        if x.kind == "var":
            return self.ref(x)
        if x.kind == "length":
            return f"len({self.ref(x)})"
        if x.kind in ("index", "entry"):
            # аргумент делится по последней запятой
            last = None
            for k, s in enumerate(x.arg):
                if isinstance(s, str) and "," in s:
                    last = k
            if last is None:
                return None
            s = x.arg[last]
            cut = s.rfind(",")
            name = x.arg[:last] + ([s[:cut]] if s[:cut] else [])
            key = s[cut + 1:]
            if x.arg[last + 1:] or not name:
                return None
            base = self.ref(Ph("var", x.scope, name))
            if x.kind == "index":
                if not key.isdigit() or str(int(key)) != key:
                    return None
                return f"{base}[{key}]"
            if not key or key.strip() != key:
                return None
            return f"{base}[{key!r}]"
        if x.kind == "val":
            if not all(isinstance(s, str) for s in x.arg):
                return None
            a = to_text(x.arg)
            gid, _, sel = a.partition(",")
            if not gid or gid.strip() != gid or ("," in a and (not sel or sel.strip() != sel)):
                return None
            return self.value_ref(gid, sel if "," in a else None)
        return None

    def expr(self, t, need):
        s = self._expr(t)
        if s is None:
            return None
        return f"({s})" if _pprec(t) < need else s

    def _expr(self, t):
        k = t[0]
        if k == "num":
            return t[1] if _py_number(t[1]) else None
        if k == "id":
            return t[1] if self.name_ok(t[1]) else None
        if k == "ph":
            x = t[1]
            if isinstance(x, Ph) and x.kind == "var":
                # голое имя в формуле - поиск по всем областям, поэтому область пишется явно
                plain = all(isinstance(s, (str, Simple)) for s in x.arg)
                text = to_text(x.arg)
                if plain and self.name_ok(text):
                    return f"{x.scope}.{text}"
                return f"{x.scope}[{repr(text) if plain else self.name_code(x.arg)}]"
            return self.ph(x)
        if k == "call":
            if t[1] not in MATH_FUNCS:
                return None
            args = [self.expr(a, 0) for a in t[2]]
            return None if None in args else f"{t[1]}({', '.join(args)})"
        if k == "un":
            if t[1] == "!":
                a = self.expr(t[2], 25)
                return None if a is None else f"not {a}"
            a = self.expr(t[2], 80)
            return None if a is None else t[1] + a
        if k == "cond":
            c, a, b = self.expr(t[1], 16), self.expr(t[2], 16), self.expr(t[3], 11)
            return None if None in (c, a, b) else f"{a} if {c} else {b}"
        op = _PY_BIN.get(t[1]) if t[1] != ">>>" else None
        if op is None:
            return None
        p = _PP[op]
        if op == "**":
            a, b = self.expr(t[2], 91), self.expr(t[3], 80)
        elif p == 30:
            a, b = self.expr(t[2], 31), self.expr(t[3], 31)
        else:
            a, b = self.expr(t[2], p), self.expr(t[3], p + 1)
        return None if None in (a, b) else f"{a} {op} {b}"


def _lit_part(s: str) -> str:
    r = repr(s)
    inner = r[1:-1]
    if r[0] == '"':
        inner = inner.replace("'", "\\'")
    return inner.replace("{", "{{").replace("}", "}}")


def py_prec(t) -> int:
    return _pprec(t)
