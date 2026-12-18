"""Оптимизатор готового кода: меньше блоков при том же поведении.

Только безопасные преобразования:
- код после `return` / `end_thread` (и после `break` / `continue` внутри цикла) в том же блоке не выполняется - убирается;
- пустой `else` в конце цепочки и пустой `if` без `else` (условия ничего не меняют) убираются;
- `x = x` убирается; подряд идущие `x += a; x += b` с целыми числами - `x += a+b` (`x += 0` не убирается:
  сервер при этом приводит значение к числу);
- формула только из целых чисел и `+ - *` считается сразу: `%math(2*3+1)` -> 7.
Циклы не трогаются: пустой `while True` - это ожидание, а не пустое место.
"""
from __future__ import annotations


from . import placeholders as P
from .meta import meta

TERMINATORS = {"control_return_function", "control_end_thread"}
LOOP_TERMINATORS = {"control_stop_repeat", "control_skip_iteration"}


class Stats(dict):
    def add(self, k, n=1):
        self[k] = self.get(k, 0) + n


def _vals(op):
    return {x.get("name"): x.get("value") for x in op.get("values") or [] if isinstance(x, dict)}


def _plain(op, keys):
    return isinstance(op, dict) and set(op) <= {"action", "values"} | set(keys)


def _num(v):
    if isinstance(v, dict) and set(v) == {"type", "number"} and v["type"] == "number":
        x = v["number"]
        if isinstance(x, (int, float)) and not isinstance(x, bool):
            return x
    return None


def _fold(tree):
    """Значение формулы из целых чисел и + - * или None."""
    k = tree[0]
    if k == "num":
        s = tree[1]
        return int(s) if s.isdigit() else None
    if k == "un" and tree[1] in ("-", "+"):
        x = _fold(tree[2])
        return None if x is None else (-x if tree[1] == "-" else x)
    if k == "bin" and tree[1] in ("+", "-", "*"):
        a, b = _fold(tree[2]), _fold(tree[3])
        if a is None or b is None:
            return None
        return a + b if tree[1] == "+" else a - b if tree[1] == "-" else a * b
    return None


class Optimizer:
    def __init__(self):
        self.m = meta()
        self.st = Stats()

    def value(self, v):
        if not isinstance(v, dict):
            return v
        if v.get("type") == "number" and isinstance(v.get("number"), str) and set(v) == {"type", "number"}:
            segs = P.parse_text(v["number"])
            if len(segs) == 1 and isinstance(segs[0], P.Math):
                try:
                    r = _fold(segs[0].tree())
                except P.MathError:
                    r = None
                if r is not None and abs(r) < 2 ** 53:
                    self.st.add("формулы посчитаны")
                    return {"type": "number", "number": r}
        if v.get("type") == "array" and isinstance(v.get("values"), list):
            return {**v, "values": [self.value(x) for x in v["values"]]}
        return v

    def ops(self, ops, in_loop=False):
        if not isinstance(ops, list):
            return ops
        out = []
        for op in ops:
            if not isinstance(op, dict):
                out.append(op)
                continue
            act = self.m.actions.get(op.get("action"))
            op = dict(op)
            if isinstance(op.get("values"), list):
                op["values"] = [dict(x, value=self.value(x.get("value"))) if isinstance(x, dict) and "value" in x
                                else x for x in op["values"]]
            if "operations" in op:
                op["operations"] = self.ops(op["operations"], in_loop or bool(act and act.is_repeat))
            if self.useless(op, out):
                continue
            out.append(op)
            aid = op.get("action")
            if _plain(op, ()) and not _vals(op) and (aid in TERMINATORS or (in_loop and aid in LOOP_TERMINATORS)):
                break
        if len(out) < len(ops):
            dead = len(ops) - len(out)
            self.st.add("блоков убрано", dead)
        return self.tidy(out)

    def useless(self, op, out) -> bool:
        aid = op.get("action")
        v = _vals(op)
        if aid == "set_variable_value" and _plain(op, ()) and set(v) == {"variable", "value"} \
                and isinstance(v["variable"], dict) and v["variable"].get("type") == "variable" \
                and v["value"] == v["variable"] and not _dynamic(v["variable"]):
            return True
        if aid in ("set_variable_increment", "set_variable_decrement") and _plain(op, ()) \
                and set(v) == {"variable", "number"}:
            n = _num(v["number"])
            prev = out[-1] if out else None
            if n is not None and isinstance(prev, dict) and prev.get("action") in (
                    "set_variable_increment", "set_variable_decrement") and _plain(prev, ()):
                pv = _vals(prev)
                pn = _num(pv.get("number"))
                if set(pv) == {"variable", "number"} and pv["variable"] == v["variable"] and pn is not None \
                        and not _dynamic(v["variable"]) \
                        and isinstance(pn, int) and isinstance(n, int):
                    total = (pn if prev["action"] == "set_variable_increment" else -pn) + \
                            (n if aid == "set_variable_increment" else -n)
                    out.pop()
                    # x += 0 не пустое: сервер приводит значение к числу (пустое -> 0, "5" -> 5), поэтому остаётся
                    out.append({"action": "set_variable_increment" if total >= 0 else "set_variable_decrement",
                                "values": [{"name": "variable", "value": v["variable"]},
                                           {"name": "number", "value": {"type": "number", "number": abs(total)}}]})
                    self.st.add("прибавления склеены")
                    return True
        return False

    def tidy(self, out):
        """Пустые else в конце цепочки и пустые if без else."""
        res = list(out)
        # с конца каждой цепочки: пустые else; затем пустой if без else
        changed = True
        while changed:
            changed = False
            for i in range(len(res) - 1, -1, -1):
                op = res[i]
                nxt = res[i + 1] if i + 1 < len(res) else None
                nxt_else = isinstance(nxt, dict) and nxt.get("action") == "else"
                if isinstance(op, dict) and op.get("action") == "else" and not op.get("operations") \
                        and not nxt_else:
                    del res[i]
                    self.st.add("пустых else убрано")
                    changed = True
                    break
                act = self.m.actions.get(op.get("action")) if isinstance(op, dict) else None
                if act and act.is_condition and act.is_container and not op.get("operations") and not nxt_else \
                        and set(op) <= {"action", "values", "operations", "selection", "is_inverted"}:
                    del res[i]
                    self.st.add("пустых if убрано")
                    changed = True
                    break
        return res


def _dynamic(var) -> bool:
    """Имя с плейсхолдером (%random% и т.п.) считается при каждом обращении: два обращения - не одна переменная."""
    return "%" in str(var.get("variable", "")) if isinstance(var, dict) else True


def _clone(v):
    """Копия JSON (быстрее deepcopy: только dict/list/скаляры)."""
    if isinstance(v, dict):
        return {k: _clone(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_clone(x) for x in v]
    return v


def optimize(data: dict, copy_input: bool = True) -> tuple[dict, dict]:
    """-> (оптимизированная копия, что сделано). copy_input=False - менять data на месте (свежий результат сборки)."""
    o = Optimizer()
    if copy_input:
        data = _clone(data)
    for h in data.get("handlers", []):
        if isinstance(h, dict) and isinstance(h.get("operations"), list):
            h["operations"] = o.ops(h["operations"])
    return data, dict(o.st)
