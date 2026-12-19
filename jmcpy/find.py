"""Поиск действий, событий, игровых значений и целей: `jmcpy find слова`.

Ответ - строки в том виде, в каком имя пишут в коде, с аргументами и значениями по умолчанию. Слова ищутся по
имени, id и русскому названию; описание учитывается, только если иначе ничего не нашлось.
"""
from __future__ import annotations

import re

from .meta import meta


def _clean(s) -> str:
    return " ".join(re.sub(r"§.", "", s or "").replace("\\n", " ").split())


def _arg(a, act) -> str:
    if a.type == "enum" and a.enum:
        rest = [x for x in a.enum if x != a.default]
        shown = "|".join(([a.default] if a.default else []) + rest[:7]) + ("|..." if len(rest) > 7 else "")
        return f"{a.id}={shown}"
    star = "*" if a.plural and [x for x in act.args if x.id not in act.returns][0] is a else ""
    many = "[]" if a.plural and not star else ""
    return f"{star}{a.id}: {a.type}{many}"


def signature(act) -> str:
    """player.send_message(*messages: text, merging=SPACES|...) или l, removed = variable.действие(...)."""
    args = [_arg(a, act) for a in act.args if a.id not in act.returns]
    call = f"{act.cls}.{act.method}({', '.join(args)})"
    if act.is_condition:
        return f"if {call}:"
    if act.is_repeat:
        out = ", ".join(act.returns)
        return f"for {out or '_'} in {call}:"
    if act.is_container:
        return f"with {call}:"
    return f"{', '.join(act.returns)} = {call}" if act.returns else call


def _stem(w: str) -> str:
    """Русское слово без окончания: "сообщения" и "сообщение" ищутся одинаково."""
    return w[:max(4, len(w) - 2)] if re.search(r"[а-я]", w) and len(w) > 4 else w


def _entries():
    """(вид, запись в коде, слова имени, название, описание)"""
    m = meta()
    for a in m.actions.values():
        yield "действие", signature(a), f"{a.method} {a.id}", f"action.{a.id}"
    for group, names in m.event_groups.items():
        for eid in names.values():
            yield "событие", f"@event.{eid}", eid, f"trigger.{eid}"
    for py, vid in m.value_py.items():
        yield "значение", f"value.{py}() -> {m.values[vid].get('type')}", f"{py} {vid}", f"game_value.{vid}"
    for t in m.targets:
        yield "цель", f"target.{t}", t, f"selection.{t}"


def find(words: list[str], limit=12) -> list[str]:
    """Строки ответа, лучшие совпадения первыми."""
    ru = meta().ru
    words = [w.lower().replace("ё", "е") for q in words for w in re.split(r"[\s.()]+", q) if w]
    words = [w for w in words if w not in ("player", "variable", "entity", "world", "value", "event")] or words
    words = [_stem(w) for w in words]
    if not words:
        return []
    exact, loose = [], []
    for kind, code, name, key in _entries():
        title, desc = _clean(ru.get(f"{key}.name")), _clean(ru.get(f"{key}.description"))
        near = f"{name} {name.replace('_', '')} {title}".lower().replace("ё", "е")
        size = len(name.split()[0])
        # короткое слово ("ник") ищется с начала слов, длинное - в любом месте
        hits = sum(re.search(rf"(?<![a-zа-я]){re.escape(w)}", near) is not None if len(w) < 4 else w in near
                   for w in words)
        if hits == len(words):
            parts = re.split(r"[\s_]+", near)
            exact.append((-sum(w in parts for w in words), size, kind, code, title, desc))
        elif hits or all(w in desc.lower().replace("ё", "е") for w in words):
            loose.append((-hits, size, kind, code, title, desc))
    got = sorted(exact) or sorted(loose)
    if not exact:  # нашлись не все слова: только строки, где их больше всего
        got = [x for x in got if x[0] == got[0][0]]
    out = []
    for _, _, kind, code, title, desc in got[:limit]:
        line = f"{code}  # {title or kind}"
        if len(got) <= 3 and desc:  # одно-два совпадения - с описанием
            line += f". {desc}"
        out.append(line)
    if len(got) > limit:
        out.append(f"и ещё {len(got) - limit}: уточните запрос")
    return out
