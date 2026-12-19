"""Списки и словари в записи [..] и {..}: какие собираются действием создания, а какие - готовым значением.

Содержимое готового значения не вычисляется: переменная внутри него осталась бы ссылкой. Поэтому `x = [a, 2]` -
действие "Создать список", а `list([a, 2])` - значение как есть. Компилятор и декомпилятор пользуются одними
правилами, чтобы код собирался обратно в те же действия."""
from __future__ import annotations

import json
import re

from .meta import meta

CREATE_LIST, CREATE_MAP, MAP_FROM = \
    "set_variable_create_list", "set_variable_create_map", "set_variable_create_map_from_values"


def room(aid, arg) -> int:
    """Сколько значений помещается в аргумент действия."""
    return len(meta().actions[aid].arg(arg).raw.get("valueSlots") or ()) or 1


def _key(k):
    try:
        return json.loads(k)
    except (TypeError, ValueError):
        return None


def dynamic(v) -> bool:
    """Значение вычисляется во время работы: переменная, игровое значение, плейсхолдер - и внутри списка."""
    if not isinstance(v, dict):
        return False
    t = v.get("type")
    if t in ("variable", "game_value"):
        return True
    if t in ("text", "number"):
        return "%" in str(v.get(t, ""))
    if t == "array":
        return any(map(dynamic, v.get("values") or ()))
    if t == "map":
        m = v.get("values") or {}
        return any(map(dynamic, m.values())) or any(dynamic(_key(k)) for k in m)
    return False


def _plain(cells) -> bool:
    return not any(isinstance(x, dict) and x.get("type") == "array" for x in cells)


def builds_list(cells) -> bool:
    """x = [..] - действие создания; иначе (длинный или вложенный список без переменных) - готовое значение."""
    return any(map(dynamic, cells)) or len(cells) <= room(CREATE_LIST, "values") and _plain(cells)


def spreads(arg) -> bool:
    """Единственный список по позиции - это значения аргумента: send_message(["а", "б"]). Где элементом может быть
    сам список (append_value([1, 2])), он остаётся одним значением."""
    return arg.plural and arg.type not in ("any", "array")


def builds_map(keys, vals) -> bool:
    return any(map(dynamic, [*keys, *vals])) or len(keys) <= room(MAP_FROM, "keys") and _plain(vals)


def mentions(v, name) -> bool:
    """В значении встречается переменная name: x = [x, 1] нельзя собирать сразу в x."""
    if isinstance(v, list):
        return any(mentions(x, name) for x in v)
    if not isinstance(v, dict):
        return False
    t = v.get("type")
    if t in ("variable", "text", "number"):
        s = str(v.get(t, ""))
        if t == "variable" and s == name:
            return True
        return "%" in s and re.search(rf"(?<!\w){re.escape(name)}(?!\w)", s) is not None
    if t == "map":
        m = v.get("values") or {}
        return mentions([*m.values(), *map(_key, m)], name)
    return t == "array" and mentions(v.get("values") or [], name)
