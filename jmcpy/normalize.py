"""Приведение JSON кода JustMC к виду для сравнения "по смыслу".

Убирает то, что не меняет поведения на сервере: число строкой или числом, пустые хвостовые слоты
массивов, пустые аргументы, значения по умолчанию у звука/зелья/местоположения, разметку
вложенных JSON-строк, тип разбора текста у имени функции/процесса (сервер берёт rawText).
"""
from __future__ import annotations

import functools
import json

from . import nbt
from .placeholders import canon
from .meta import meta

from .consts import EMPTY_DESC as _EMPTY_DESC
from .consts import EMPTY_ITEM as EMPTY_ICON
from .consts import JAVA_NUM

EMPTY_DESC = json.loads(_EMPTY_DESC)


def _num(x):
    """Число для сравнения. NaN -> "NaN" (иначе NaN != NaN); строки, которые Java не прочтёт
    как число (1_000, inf), остаются текстом."""
    if isinstance(x, bool):
        return x
    if isinstance(x, (int, float)):
        if x != x:
            return "NaN"
        if x in (float("inf"), float("-inf")):
            return "Infinity" if x > 0 else "-Infinity"
        return float(x)
    if isinstance(x, str):
        if not JAVA_NUM.fullmatch(x.strip()):
            return x
        try:
            return float(x)
        except ValueError:
            return x
    return x


def _json(s):
    if isinstance(s, str):
        try:
            return json.loads(s)
        except ValueError:
            return s
    return s


@functools.lru_cache(4096)
def _item(b64: str):
    """Предмет в виде для сравнения; одинаковые предметы (и обе стороны сравнения) разбираются один раз."""
    return nbt.comparable(nbt.decode_item(b64))


def value(v):
    if not isinstance(v, dict) or not v:
        return None if v in ({}, None) else v
    t = v.get("type")
    o = dict(v)
    if t == "number":
        o["number"] = canon(_num(v.get("number")))
    elif t == "text":
        o["text"] = canon(v.get("text", ""))
        # без parsing или с неизвестным - legacy (так читает сервер: обратная совместимость)
        if o.get("parsing") not in ("plain", "legacy", "minimessage", "json"):
            o["parsing"] = "legacy"
    elif t in ("variable", "enum") and "variable" in v:
        o["variable"] = canon(v.get("variable"))
    elif t in ("location", "vector"):
        for k in ("x", "y", "z", "yaw", "pitch"):
            if k in o:
                o[k] = _num(o[k])
        if t == "location":
            o.setdefault("yaw", 0.0)
            o.setdefault("pitch", 0.0)
    elif t == "sound":
        o = {"type": "sound", "sound": v.get("sound"), "volume": _num(v.get("volume", 1.0)),
             "pitch": _num(v.get("pitch", 1.0)), "variation": v.get("variation", ""),
             "source": v.get("source", "MASTER")}
    elif t == "potion":
        o = {"type": "potion", "potion": v.get("potion"), "amplifier": _num(v.get("amplifier", 0)),
             "duration": _num(v.get("duration", 0))}
    elif t == "particle":
        o = {k: (x if k in ("type", "particle_type", "material") else _num(x)) for k, x in v.items()}
    elif t == "item" and isinstance(v.get("item"), str):
        try:
            o = {"type": "item", "nbt": _item(v["item"])}
        except Exception:
            pass
    elif t == "game_value":
        gv = meta().values.get(v.get("game_value"))
        if gv is not None and gv.get("selector") is None:
            o.pop("selection", None)  # сервер не читает выборку у такого значения
        else:
            o["selection"] = _json(v.get("selection"))
    elif t == "array":
        vals = [value(x) for x in v.get("values", [])]
        while vals and vals[-1] is None:
            vals.pop()
        o["values"] = vals
    elif t == "map":
        o["values"] = [[value(_json(k)), value(x)] for k, x in v.get("values", {}).items()]
    elif t == "parameter":
        o = {k: _json(x) if k in ("description", "default_value", "slots", "description_slots", "elements") else x
             for k, x in v.items()}
        o.setdefault("description", EMPTY_DESC)  # компилятор пишет пустое описание всегда
        o["default_value"] = value(o.get("default_value"))  # нет default_value - то же, что "{}"
        if o.get("type_key") == "enum":
            o.setdefault("default_element", "")
        if isinstance(o.get("elements"), list):
            o["elements"] = [_json(e) for e in o["elements"]]
            for e in o["elements"]:
                if isinstance(e, dict):
                    e.setdefault("display_name", EMPTY_DESC)
        for k in ("slot", "description_slot"):
            if k in o:
                o[k] = _num(o[k])
    return o


def gson_bool(v) -> bool:
    """Как сервер читает true/false: булево как есть, строка - "true" без учёта регистра, прочее - false."""
    if isinstance(v, bool):
        return v
    return isinstance(v, (str, int, float)) and str(v).strip().lower() == "true"


OP_KEYS = {"action", "values", "selection", "operations", "is_inverted", "conditional"}


def legacy_op(o, deep=True):
    """Старая запись операции -> нынешняя (то же по смыслу для сервера):
    is_inverted строкой, conditional строкой с id. Прочие ключи сервер не читает и не сохраняет - убираем."""
    if not isinstance(o, dict):
        return o
    o = {k: v for k, v in o.items() if k in OP_KEYS}
    if "is_inverted" in o and not isinstance(o["is_inverted"], bool):
        o["is_inverted"] = gson_bool(o["is_inverted"])
    c = o.get("conditional")
    if c is None:
        o.pop("conditional", None)  # "conditional": null - то же, что его нет
    elif isinstance(c, str):
        o["conditional"] = {"action": c, "is_inverted": False}
    elif isinstance(c, dict) and "is_inverted" in c and not isinstance(c["is_inverted"], bool):
        o["conditional"] = dict(c, is_inverted=gson_bool(c["is_inverted"]))
    if deep and isinstance(o.get("operations"), list):
        o["operations"] = [legacy_op(x) for x in o["operations"]]
    return o


_CREATE = {"set_variable_create_list", "set_variable_create_map", "set_variable_create_map_from_values"}


def op(o):
    o = legacy_op(o, deep=False)  # вложенные операции op() разберёт сам
    out = {"action": o.get("action")}
    sel = o.get("selection")
    if sel is not None:
        out["selection"] = sel
    vals = {}
    for x in o.get("values", []) or []:
        nv = value(x.get("value"))
        if nv is None:
            continue
        vals[x.get("name")] = nv
    a = out["action"]
    if a in ("call_function", "start_process"):
        nk = "function_name" if a == "call_function" else "process_name"
        n = vals.get(nk)
        if isinstance(n, dict) and n.get("type") == "text":
            vals[nk] = {"type": "text", "text": canon(n.get("text"))}
        if vals.get("args") == {"type": "map", "values": []}:
            del vals["args"]
    if a in _CREATE:  # пустой список значений - то же, что его отсутствие
        for k in ("keys", "values"):
            if vals.get(k) == {"type": "array", "values": []}:
                del vals[k]
    out["values"] = vals
    if o.get("is_inverted"):
        out["is_inverted"] = True
    if o.get("conditional") is not None:
        c = o["conditional"]
        out["conditional"] = {"action": c.get("action"), "is_inverted": bool(c.get("is_inverted"))} \
            if isinstance(c, dict) else c
    ops = [op(x) for x in o.get("operations", []) or []]
    if ops:
        out["operations"] = ops
    return out


def handler(h):
    out = {k: h[k] for k in ("type", "position", "event", "name", "custom_data") if k in h}
    p = out.get("position")
    if isinstance(p, float) and p.is_integer():  # 0.0 - та же позиция, что 0 (так пишут старые выгрузки)
        out["position"] = int(p)
    if h.get("type") in ("function", "process"):
        vals = {}
        for x in h.get("values", []) or []:
            nv = value(x.get("value"))
            if nv is None:
                continue
            vals[x.get("name")] = nv
        if vals.get("is_hidden") == {"type": "enum", "enum": "FALSE"}:
            del vals["is_hidden"]
        if vals.get("description") == {"type": "array", "values": []}:
            del vals["description"]
        if vals.get("icon") in ({"type": "item", "item": EMPTY_ICON}, {"type": "item", "nbt": None}):
            del vals["icon"]
        if vals.get("parameters") == {"type": "array", "values": []}:
            del vals["parameters"]
        out["values"] = vals
    out["operations"] = [op(x) for x in h.get("operations", []) or []]
    return out


def normalize(data: dict) -> dict:
    hs = [handler(h) for h in data.get("handlers", [])]
    hs.sort(key=lambda h: (h.get("position") if isinstance(h.get("position"), (int, float)) else -1,
                           h.get("type", ""), str(h.get("name", h.get("event", "")))))
    return {"handlers": hs}


def same(a, b) -> bool:
    """Структуры равны вместе с типами: 1, 1.0 и True - разные значения."""
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        return len(a) == len(b) and all(k in b and same(x, b[k]) for k, x in a.items())
    if isinstance(a, list):
        return len(a) == len(b) and all(map(same, a, b))
    return a == b


def diff(a, b, path="$"):
    """Первое различие двух нормализованных структур: строка или None."""
    if path == "$" and same(a, b):
        return None
    if type(a) is not type(b):
        return f"{path}: {a!r:.200} != {b!r:.200}"
    if isinstance(a, dict):
        for k in sorted(set(a) | set(b), key=str):
            if k not in a or k not in b:
                return f"{path}.{k}: {'нет слева' if k not in a else 'нет справа'} ({(a.get(k) if k in a else b.get(k))!r:.200})"
            d = diff(a[k], b[k], f"{path}.{k}")
            if d:
                return d
        return None
    if isinstance(a, list):
        for i, (x, y) in enumerate(zip(a, b)):
            d = diff(x, y, f"{path}[{i}]")
            if d:
                return d
        if len(a) != len(b):
            return f"{path}: длина {len(a)} != {len(b)}"
        return None
    return None if a == b else f"{path}: {a!r:.200} != {b!r:.200}"
