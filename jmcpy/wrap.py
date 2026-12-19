"""Разбиение длинных строк кода.

Сервер не принимает строку шире 67 блоков (блок - 1, блок с телом - 2 + ширина тела). Лишнее выносится в скрытые
функции `<строка>.N`: подряд идущие блоки заменяются вызовом, строчные переменные передаются параметрами.
Выход из куска (return, break, continue, конец потока) в скрытой функции ставит флаг-ссылку и выходит из неё,
а строка после вызова повторяет тот же выход по флагу. Строчная переменная, которую
кусок пишет и которая нужна дальше, передаётся параметром-ссылкой (тип "переменная"): сервер читает и пишет её
у вызывающей строки. Так нельзя только с set_variable_purge (он удалил бы саму ссылку) и с именами-плейсхолдерами.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass

from .consts import EMPTY_DESC, TEMP
from .meta import meta
from .placeholders import parse_text, to_text

WIDEST = 67
PARAM_SLOTS = 27  # ячейки параметров 0..26, описаний 27..53 (до 9 - как в студии: 0..8 и 9..17)
LEAVES = {"control_return_function", "control_end_thread", "control_break_label", "control_call_exception"}
LOOP_LEAVES = {"control_stop_repeat", "control_skip_iteration"}
BLOCKS = {"controller_measure_time", "controller_isolated_selection", "controller_label"}
_WORD = re.compile(r"\w+")


def width(ops) -> int:
    return sum(2 + width(o.get("operations")) if "operations" in o else 1 for o in ops or [])


def handler_width(h) -> int:
    return width(h.get("operations"))


def _jdump(o) -> str:
    return json.dumps(o, ensure_ascii=False, separators=(",", ":"))


@dataclass
class _Unit:
    start: int
    end: int
    width: int
    leaves: bool
    mentions: dict
    writes: set
    purges: bool
    exits: set
    n_exits: int


@dataclass
class _Run:
    start: int
    end: int
    width: int
    passed: list
    refs: set
    exits: set


def _joined(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return out


def _line_vars(v, out, texts=False):
    if isinstance(v, list):
        for x in v:
            _line_vars(x, out, texts)
    elif isinstance(v, dict):
        if v.get("type") == "variable" and v.get("scope") == "line" and isinstance(v.get("variable"), str):
            out.add(v["variable"])
        for x in v.values():
            _line_vars(x, out, texts)
    elif texts and isinstance(v, str) and "_line(" in v:
        _named(parse_text(v), out)


def _named(segs, out):
    """Имена строчных переменных из плейсхолдеров текста."""
    for x in segs:
        arg = getattr(x, "arg", None)
        if arg is None:
            continue
        if getattr(x, "scope", None) == "line":
            out.add(to_text(arg))
        _named(arg, out)


EXIT_CODE = {"control_return_function": 1, "control_stop_repeat": 2, "control_skip_iteration": 3,
             "control_end_thread": 4}
FLAG = TEMP + "exit"  # флаг выхода из скрытой функции (строчная, передаётся ссылкой)


def _loop(op) -> bool:
    return str(op.get("action")).startswith("repeat_")


def _exits(op, in_loop, out) -> int:
    """Выходы из куска, которые можно повторить по флагу: виды -> out, -> сколько их."""
    a = op.get("action")
    if a in EXIT_CODE and (a not in LOOP_LEAVES or not in_loop):
        out.add(a)
        return 1
    loop = in_loop or _loop(op)
    return sum(_exits(c, loop, out) for c in op.get("operations") or [])


def _blocking(op, in_loop) -> bool:
    """Выход, который по флагу не повторить (break метки, исключение)."""
    a = op.get("action")
    if a in LEAVES and a not in EXIT_CODE:
        return True
    loop = in_loop or _loop(op)
    return any(_blocking(c, loop) for c in op.get("operations") or [])


def _flag_set(code):
    return {"action": "set_variable_value", "values": [
        {"name": "variable", "value": {"type": "variable", "variable": FLAG, "scope": "line"}},
        {"name": "value", "value": {"type": "number", "number": code}}]}


_FLAG_JSON = _jdump(_flag_set(0)["values"][0]["value"])


def _replace_exits(ops, in_loop):
    """Выходы из куска -> флаг + выход из скрытой функции."""
    out = []
    for op in ops:
        a = op.get("action")
        if a in EXIT_CODE and (a not in LOOP_LEAVES or not in_loop):
            out += [_flag_set(EXIT_CODE[a]), {"action": "control_return_function", "values": []}]
            continue
        if "operations" in op:
            op = dict(op, operations=_replace_exits(op["operations"], in_loop or _loop(op)))
        out.append(op)
    return out


def _opens(op) -> bool:
    """Тело можно делить: условия, циклы и блоки, которые выполняются сразу и на месте."""
    a = str(op.get("action"))
    return "operations" in op and (a.startswith(("repeat_", "if_")) or a == "else" or a in BLOCKS)


def _dynamic(name) -> re.Pattern | None:
    """Имя с плейсхолдером -> выражение для имён, которыми оно может оказаться."""
    a = name.find("%")
    if a < 0:
        return None
    b = max(name.rfind("%"), name.rfind(")")) + 1
    return re.compile(re.escape(name[:a]) + ".*" + re.escape(name[b:] if b > a + 1 else ""), re.S)


class Wrap:
    def __init__(self, names):
        self.m = meta()
        self.names = set(names)
        self.added: list[dict] = []

    def line(self, h) -> bool:
        ops = h.get("operations")
        if not isinstance(ops, list) or width(ops) <= WIDEST:
            return True
        self.root = ops
        self.host = str(h.get("name", h.get("event")))
        self.params = set()
        self.ref_params = set()  # параметры-ссылки (variable): в скрытую функцию тоже ссылкой
        for x in h.get("values", []) or []:
            if x.get("name") == "parameters":
                for p in (x.get("value") or {}).get("values", []) or []:
                    if isinstance(p, dict) and isinstance(p.get("name"), str):
                        self.params.add(p["name"])
                        if p.get("value_type") == "variable" and p.get("type_key", "singular") == "singular":
                            self.ref_params.add(p["name"])
        self.line_vars = set(self.params)
        _line_vars(ops, self.line_vars, texts=True)
        # line[f"x{i}"]: какие ещё переменные строки это может быть
        rx = {d: p for d in self.line_vars if (p := _dynamic(d)) is not None}
        self.same_as = {d: [v for v in self.line_vars if v != d and (
            p.fullmatch(v) or v in rx and rx[v].fullmatch(d))] for d, p in rx.items()}
        self.everywhere = None
        return self.fit(ops, WIDEST, False, {})

    # ---------- подбор ----------

    def fit(self, ops, room, looped, later) -> bool:
        while width(ops) > room:
            run = self.best_run(ops, looped, later)
            if run is not None:
                self.move(ops, run)
            elif not self.shrink(ops, width(ops) - room, looped, later):
                return False
        return True

    def shrink(self, ops, excess, looped, later) -> bool:
        bodies = [i for i, op in enumerate(ops) if _opens(op)]
        bodies.sort(key=lambda i: -width(ops[i]["operations"]))
        for i in bodies:
            op = ops[i]
            inside = op["operations"]
            before = width(inside)
            after = _joined(later, self.mentions(ops[i + 1:]))
            self.fit(inside, max(0, before - excess), looped or _loop(op), after)
            if width(inside) < before:
                return True
        return False

    def units(self, ops):
        out = []
        i = 0
        while i < len(ops):
            j = i + 1
            while j < len(ops) and ops[j].get("action") == "else":
                j += 1
            if ops[i] == _flag_set(0):  # сброс флага, вызов и проверки после него - одно целое
                j = min(j + 1, len(ops))
                while j < len(ops) and ops[j].get("action") == "if_variable_equals" and _FLAG_JSON in _jdump(ops[j]):
                    j += 1
            part = ops[i:j]
            writes = set()
            for op in part:
                self.writes(op, writes)
            exits = set()
            n = sum(_exits(op, False, exits) for op in part)
            out.append(_Unit(i, j, width(part), any(_blocking(op, False) for op in part), self.mentions(part),
                             writes, '"set_variable_purge"' in _jdump(part), exits, n))
            i = j
        return out

    def best_run(self, ops, looped, later):
        units = self.units(ops)
        if self.everywhere is None:
            self.everywhere = self.mentions(self.root)
        after = [later] * (len(units) + 1)
        for i in range(len(units) - 1, -1, -1):
            after[i] = _joined(after[i + 1], units[i].mentions)
        found = []
        for first in range(len(units)):
            w = 0
            exits: set = set()
            extra = 0  # выход в скрытой функции - два блока: флаг и return
            for last in range(first, len(units)):
                u = units[last]
                w += u.width
                extra += u.n_exits
                exits |= u.exits
                if u.leaves or w + extra > WIDEST:
                    break
                gain = w - (1 + (1 + 3 * len(exits) if exits else 0))  # вызов (+ сброс флага и проверки)
                if gain >= 1:
                    found.append((gain, first, last, frozenset(exits)))
        found.sort(key=lambda x: -x[0])
        for gain, first, last, exits in found:  # самый выгодный из тех, что можно вынести
            part = units[first:last + 1]
            purges = any(u.purges for u in part)
            if exits and purges:
                continue
            inside: dict = {}
            for u in part:
                for k, v in u.mentions.items():
                    inside[k] = inside.get(k, 0) + v
            r = self.passed(inside, set().union(*(u.writes for u in part)), looped, after[last + 1], purges, exits)
            if r is not None:
                return _Run(part[0].start, part[-1].end, gain, r[0], r[1], set(exits))
        return None

    def used_outside(self, name, inside) -> bool:
        return name in self.params or self.everywhere.get(name, 0) > inside.get(name, 0)

    def passed(self, inside, written, looped, after, purges=False, exits=()):
        """-> (параметры, какие из них ссылки) или None, если кусок не вынести."""
        refs = {FLAG} if exits else set()
        for name in written:
            if name in self.ref_params:
                continue  # запись через ссылку дойдёт до вызывающего
            lost = (self.used_outside(name, inside) or not name.startswith(TEMP)) if looped \
                else after.get(name, 0) > 0
            if lost:
                if purges or "%" in name:
                    return None
                refs.add(name)  # нужна дальше: ссылкой, запись дойдёт до вызывающего
        out = sorted({n for n in inside if self.used_outside(n, inside)} | refs)
        if any("%" in n for n in out):  # имя с плейсхолдером считалось бы уже в скрытой функции
            return None
        return None if len(out) > PARAM_SLOTS else (out, refs)

    # ---------- перенос ----------

    def move(self, ops, run):
        n = 1
        while f"{self.host}.{n}" in self.names:
            n += 1
        name = f"{self.host}.{n}"
        self.names.add(name)
        part = ops[run.start:run.end]
        if run.exits:
            part = _replace_exits(part, False)
            self.line_vars.add(FLAG)
        self.added.append(self.function(name, run.passed, part, self.ref_params | run.refs))
        repl = [self.call(name, run.passed)]
        if run.exits:  # сбросить флаг, вызвать, повторить выход по флагу
            repl = [_flag_set(0)] + repl + [{
                "action": "if_variable_equals", "values": [
                    {"name": "value", "value": {"type": "variable", "variable": FLAG, "scope": "line"}},
                    {"name": "compare", "value": {"type": "array", "values": [
                        {"type": "number", "number": EXIT_CODE[a]}]}}],
                "operations": [{"action": a, "values": []}]} for a in sorted(run.exits, key=EXIT_CODE.get)]
        ops[run.start:run.end] = repl
        self.everywhere = None

    @staticmethod
    def call(name, passed):
        args = {_jdump({"type": "text", "text": p, "parsing": "plain"}): {"type": "variable", "variable": p,
                                                                         "scope": "line"} for p in passed}
        return {"action": "call_function", "values": [
            {"name": "function_name", "value": {"type": "text", "text": name, "parsing": "plain"}},
            {"name": "args", "value": {"type": "map", "values": args}}]}

    @staticmethod
    def function(name, passed, body, refs=()):
        shift = 9 if len(passed) <= 9 else 27
        params = [{"type": "parameter", "type_key": "singular", "description": EMPTY_DESC, "name": p,
                   "value_type": "variable" if p in refs else "any", "is_required": "true", "default_value": "{}",
                   "slot": i,
                   "description_slot": i + shift} for i, p in enumerate(passed)]
        values = [{"name": "is_hidden", "value": {"type": "enum", "enum": "TRUE"}}]
        if params:
            values.append({"name": "parameters", "value": {"type": "array", "values": params}})
        return {"type": "function", "position": 0, "name": name, "values": values, "operations": body}

    # ---------- переменные ----------

    def writes(self, op, out):
        act = self.m.actions.get(op.get("action"))
        for x in op.get("values", []) or []:
            if not isinstance(x, dict):
                continue
            if x.get("name") == "args":
                if op.get("action") == "call_function":  # параметр-ссылка (var) может записать в переменную
                    _line_vars(x.get("value"), out)
                continue
            a = act.arg(x.get("name")) if act else None
            if a is None or a.type == "variable":
                _line_vars(x.get("value"), out)
        for c in op.get("operations") or []:
            self.writes(c, out)
        for d in [x for x in out if x in self.same_as]:
            out.update(self.same_as[d])

    def mentions(self, node) -> dict:
        text = _jdump(node)
        out: dict = {}
        for m in _WORD.finditer(text):
            w = m.group()
            if w in self.line_vars:
                out[w] = out.get(w, 0) + 1
        for name in self.line_vars:
            if _WORD.fullmatch(name):
                continue
            spelled = _jdump(name)[1:-1]
            cnt = 0
            at = text.find(spelled)
            while at >= 0:
                end = at + len(spelled)
                if (at == 0 or not _word_char(text[at - 1])) and (end == len(text) or not _word_char(text[end])):
                    cnt += 1
                at = text.find(spelled, at + 1)
            if cnt:
                out[name] = cnt
        for d, n in [(d, out[d]) for d in self.same_as if d in out]:
            for v in self.same_as[d]:
                out[v] = out.get(v, 0) + n
        return out


def _word_char(c) -> bool:
    return c.isalnum() or c == "_"


def fit_lines(data: dict) -> tuple[dict, list[str]]:
    """Разбить строки шире 67 блоков. -> (данные, имена строк, которые уложить не удалось)."""
    hs = data.get("handlers", [])
    if all(handler_width(h) <= WIDEST for h in hs):
        return data, []
    names = {h["name"] for h in hs if isinstance(h.get("name"), str)}
    w = Wrap(names)
    failed = []
    for h in hs:
        if not w.line(h):
            failed.append(str(h.get("name", h.get("event"))))
    nxt = max((h["position"] + 1 for h in hs if isinstance(h.get("position"), int)), default=0)
    for f in w.added:
        f["position"] = nxt
        nxt += 1
        hs.append(f)
    return data, failed
