"""Генерирует jmcpy/api.py - действия (player, entity, ...), события (event) и игровые значения (value)
с группами-категориями и описаниями по-русски, для подсказок IDE и ИИ.

    python -m jmcpy update        # скачать данные и перегенерировать
    python tools/gen_api.py       # только перегенерировать из jmcpy/data
"""
from pathlib import Path

from .meta import CLASSES, method_name, meta

_api = Path(__file__).resolve().parent / "api.py"

TYPES = {
    "text": "str", "number": "_d.number", "location": "_d.location", "vector": "_d.vector", "item": "_d.item",
    "block": "_d.block", "sound": "_d.sound", "particle": "_d.particle", "potion": "_d.potion", "array": "list",
    "map": "dict", "any": "Any", "variable": "Any", "cell": "_d.cell",
}
RET = dict(TYPES, number="float", enum="str")
NS_DOC = {
    "player": "Действия и условия игрока: player.send_message(...), player.is_sneaking().",
    "entity": "Действия и условия сущности.",
    "world": "Действия и условия игры (мира): блоки, сущности, события, табло.",
    "variable": "Действия с переменными (результат - в переменную: x = variable.add(a, b)) и их условия.",
    "select": "Выбор целей: select.last_entity(), select.entity_by_conditional(<условие>).",
    "repeat": "Циклы: for i in repeat.multi_times(10): ...",
    "controller": "Блоки-контроллеры: with controller.catch_exception() as err: ...",
    "code": "Управление кодом: code.wait(20), code.end_thread() (return/break/continue - обычными словами).",
}
# Ключи локализации названий категорий действий
CAT_LOC = {
    "player": "player_action", "entity": "entity_action", "game": "game_action", "set_variable": "set_variable_action",
    "select": "select_action", "if_player": "if_player", "if_entity": "if_entity", "if_game": "if_game",
    "if_variable": "if_variable",
}


_ENUM_INLINE = 6  # варианты аргумента в описании действия, если их не больше; иначе - ссылка на enums


def doc_lines(m, key_prefix, act=None):
    """Строки описания: название, описание, аргументы списком, id. Оформление - в docstring()."""
    ru = m.ru
    out = []
    name = ru.get(f"{key_prefix}.name")
    if name:
        out.append(name)
    desc = ru.get(f"{key_prefix}.description")
    if desc:
        out.append(desc.replace("\\n", " "))
    if act is not None:
        if act.args:
            out.append("Аргументы:")
        for g in act.args:
            an = ru.get(f"{key_prefix}.argument.{g.id}.name", "")
            line = f"- `{g.id}`" + (f" - {an}" if an else "")
            if g.enum and len(g.enum) <= _ENUM_INLINE:
                parts = []
                for e in g.enum:
                    en = ru.get(f"{key_prefix}.argument.{g.id}.enum.{e.lower()}.name")
                    parts.append(f"`{e}`" + (f" ({en})" if en else ""))
                line += ": " + ", ".join(parts)
            elif g.enum:
                line += f": `enums.{m.enum_arg_py.get(g.id, g.id)}`, вариантов: {len(g.enum)}"
            out.append(line)
        out.append(f"id: `{act.id}`")
    return out


def docstring(lines, indent):
    """Описание для подсказок редактора. Редактор показывает его как Markdown: строки без пустой строки между
    ними склеиваются в абзац, поэтому абзацы разделены пустой строкой, а пункты списка (`- `) идут подряд."""
    lines = [ln for ln in lines if ln is not None]
    if not lines:
        return ""
    md = []
    for ln in lines:
        item = ln.startswith("- ")
        if md and not (item and md[-1].startswith("- ")) and ln:
            md.append("")
        md.append(ln)
    body = "\n".join((indent + ln if ln else "") for ln in md)
    body = body.replace("\\", "\\\\").replace('"""', '\\"\\"\\"')
    return f'{indent}"""\n{body}\n{indent}"""\n'


def arg_type(g):
    if g.type == "enum" and g.enum:
        t = "Literal[" + ", ".join([repr(e) for e in g.enum]
                                   + ["True, False"] * ({"TRUE", "FALSE"} <= set(g.enum))) + "]"
    else:
        t = TYPES.get(g.type, "Any")
    if g.plural:
        t = f"list[{t}] | {t}"
    return t


def method(a, m, indent):
    params = []
    known = [g for g in a.args if g.id not in a.returns]
    for i, g in enumerate(known):
        if i == 0 and g.plural:
            # множественный первый аргумент: элементы позиционно или списком по имени
            params.append(f"*{method_name(g.id)}: {arg_type(g).split(' | ')[-1]}")
            continue
        params.append(f"{method_name(g.id)}: {arg_type(g)} = None")
    if not (known and known[0].plural):
        params.append("*")
    params.append("select: _d._Selection | None = None")
    if a.is_condition:
        ret = "bool"
    elif a.returns:
        rts = []
        for r in a.raw.get("returns", []):
            rt = RET.get(r["type"], "Any")
            rts.append(f"list[{rt}]" if r.get("plural") else rt)
        ret = rts[0] if len(rts) == 1 else "tuple[" + ", ".join(rts) + "]"
    else:
        ret = "None"
    lines = doc_lines(m, f"action.{a.id}", a)
    if a.returns:
        lines.append("Возвращает: " + ", ".join(f"`{r}`" for r in a.returns))
    return (f"{indent}@staticmethod\n{indent}def {a.method}({', '.join(params)}) -> {ret}:\n"
            + docstring(lines, indent + "    ") + f"{indent}    ...\n\n")


def group_title(m, a):
    sub = a.raw.get("subcategory")
    cat = CAT_LOC.get(a.category)
    if cat and sub:
        return m.ru.get(f"category.{cat}.subcategory.{sub}.name"), m.ru.get(
            f"category.{cat}.subcategory.{sub}.description")
    if a.is_condition:
        return "Условия", None
    return "Прочее", None


def gen():
    meta.cache_clear()  # данные могли только что обновиться
    m = meta()
    out = [
        '"""СГЕНЕРИРОВАНО jmcpy/gen_api.py из justmc-assets - не править руками.\n\n'
        "Действия, события и игровые значения JustMC Creative+ с группами по категориям.\n"
        'Код не выполняется: его читает компилятор jmcpy."""\n',
        "from __future__ import annotations\n\n",
        "from typing import Any, Final, Literal\n\n",
        "from . import dsl as _d\n\n",
        '__all__ = ["player", "entity", "world", "variable", "select", "repeat", "controller", "code", "value", '
        '"event", "enums", "target"]\n\n',
    ]

    # ---- действия ----
    for cls in CLASSES:
        acts = sorted((a for a in m.by_py.values() if a.cls == cls), key=lambda a: a.method)
        groups = {}
        for a in acts:
            if a.group:
                groups.setdefault(a.group, []).append(a)
        for g, ga in sorted(groups.items()):
            title, desc = group_title(m, ga[0])
            out.append(f"\nclass _{cls}_{g}:\n")
            out.append(docstring([x for x in (title, desc) if x] + [f"{cls}.{g}.<действие>(...)"], "    "))
            out.append("\n")
            for a in ga:
                out.append(method(a, m, "    "))
        out.append(f"\nclass {cls}:\n")
        gl = [NS_DOC.get(cls, "")]
        if groups:
            gl.append("Группы (`" + cls + ".<группа>.`):")
            for g, ga in sorted(groups.items()):
                title, _ = group_title(m, ga[0])
                gl.append(f"- `{g}` - {title}")
        out.append(docstring(gl, "    "))
        out.append("\n")
        for g, ga in sorted(groups.items()):
            title, _ = group_title(m, ga[0])
            out.append(f"    {g} = _{cls}_{g}\n")
            out.append(docstring([title or g], "    "))
        out.append("\n")
        for a in acts:
            if a.group:
                out.append(f"    {a.method} = _{cls}_{a.group}.{a.method}\n")
            else:
                out.append(method(a, m, "    "))

    # ---- игровые значения ----
    def value_method(vid, indent):
        v = m.values[vid]
        ret = RET.get(v.get("type"), "Any")
        sel = "select: _d._Selection | None = None" if v.get("selector") is not None else ""
        lines = doc_lines(m, f"game_value.{vid}") + [f"id: `{vid}`"]
        if v.get("worksWith"):
            lines.append("Работает с: " + ", ".join(v["worksWith"]))
        return (f"{indent}@staticmethod\n{indent}def {method_name(vid)}({sel}) -> {ret}:\n"
                + docstring(lines, indent + "    ") + f"{indent}    ...\n\n")

    for g, ids in sorted(m.value_groups.items()):
        cat = m.values[next(iter(ids.values()))]["category"]
        title = m.ru.get(f"menu.game_values.{cat}.title", cat)
        desc = m.ru.get(f"menu.game_values.{cat}.description")
        out.append(f"\nclass _value_{g}:\n")
        out.append(docstring([x for x in (title, desc) if x] + [f"value.{g}.<значение>()"], "    "))
        out.append("\n")
        for py, vid in sorted(ids.items()):
            out.append(value_method(vid, "    "))
    out.append("\nclass value:\n")
    gl = ["Игровые значения: value.location(), value.location(select=\"victim_entity\").",
          "Группы (`value.<группа>.`):"]
    for g, ids in sorted(m.value_groups.items()):
        cat = m.values[next(iter(ids.values()))]["category"]
        gl.append(f"- `{g}` - {m.ru.get(f'menu.game_values.{cat}.title', cat)}")
    gl.append("Значение, которого нет в данных: value(\"id\", select=\"default\").")
    out.append(docstring(gl, "    "))
    out.append("    def __new__(cls, game_value_id: str, select: _d._Selection | None = \"default\") -> Any: ...\n\n")
    for g, ids in sorted(m.value_groups.items()):
        out.append(f"    {g} = _value_{g}\n")
    out.append("\n")
    for g, ids in sorted(m.value_groups.items()):
        for py, vid in sorted(ids.items()):
            out.append(f"    {py} = _value_{g}.{py}\n")

    # ---- события ----
    def event_attr(py, eid, indent):
        e = m.events[eid]
        lines = doc_lines(m, f"trigger.{eid}") + [f"id: `{eid}`"]
        if e.get("cancellable"):
            lines.append("Отменяемое: `world.cancel_event()`")
        return f"{indent}{py}: Final = _d._Event({eid!r})\n" + docstring(lines, indent)

    for cat, ids in sorted(m.event_groups.items()):
        out.append(f"\nclass _event_{cat}:\n")
        title = m.ru.get(f"category.{cat}_event.name", cat)
        out.append(docstring([title, f"@event.{cat}.<событие>"], "    "))
        out.append("\n")
        for py, eid in sorted(ids.items()):
            out.append(event_attr(py, eid, "    "))
    out.append("\nclass _events(_d._Events):\n")
    gl = ["События: @event.player_join или по группам @event.player.join; с настройками @event.player_join(position=3).",
          "Группы:"]
    for cat in sorted(m.event_groups):
        gl.append(f"- `{cat}` - {m.ru.get(f'category.{cat}_event.name', cat)}")
    out.append(docstring(gl, "    "))
    out.append("\n")
    for cat in sorted(m.event_groups):
        out.append(f"    {cat} = _event_{cat}\n")
    out.append("\n")
    for eid in sorted(m.events):
        out.append(event_attr(method_name(eid), eid, "    "))
    out.append("\n\nevent = _events()\n")

    # ---- перечисления аргументов ----
    for py, vals in sorted(m.enums.items()):
        acts = sorted({aid for aid in vals.values()})
        out.append(f"\nclass _enum_{py}:\n")
        an = None
        for aid in acts:
            an = m.ru.get(f"action.{aid}.argument.{m.actions[aid].arg(py.rstrip('_')) and m.actions[aid].arg(py.rstrip('_')).id or py}.name")
            if an:
                break
        users = [a.id for a in m.actions.values() if any(g.enum and method_name(g.id) == py for g in a.args)]
        out.append(docstring([x for x in (an,) if x] + [f"`{py}=\"<ВАРИАНТ>\"` или `{py}=enums.{py}.<ВАРИАНТ>`",
                                                         "Используется в: " + ", ".join(f"`{u}`" for u in users[:12])
                                                         + (" и других" if len(users) > 12 else "")], "    "))
        out.append("\n")
        for e, aid in vals.items():
            act = m.actions[aid]
            gid = next(g.id for g in act.args if method_name(g.id) == py)
            en = m.ru.get(f"action.{aid}.argument.{gid}.enum.{e.lower()}.name")
            out.append(f"    {e}: Final = {e!r}\n")
            if en:
                out.append(docstring([en], "    "))
    out.append("\n\nclass enums:\n")
    out.append(docstring(["Варианты аргументов-перечислений. Короче писать строкой: player.send_message(\"a\", merging=\"SPACES\"),",
                          "редактор предлагает варианты внутри кавычек. Равнозначно: merging=enums.merging.SPACES."], "    "))
    out.append("\n")
    for py in sorted(m.enums):
        out.append(f"    {py} = _enum_{py}\n")

    # ---- цели ----
    out.append("\n\nclass target:\n")
    out.append(docstring(["Цели действий и игровых значений: player.send_message(\"a\", select=target.all_players),",
                          "value.uuid(select=target.victim_entity). Блок `with target.killer_player:` ставит цель всем",
                          "действиям игрока и сущности внутри. Строка \"all_players\" тоже годится."], "    "))
    out.append("\n")
    for t in m.targets:
        out.append(f"    {t}: Final = {t!r}\n")
        lines = [x for x in (m.ru.get(f"selection.{t}.name"), m.ru.get(f"selection.{t}.description")) if x]
        if t == "default":
            lines = ["Цель по умолчанию для события"]
        if lines:
            out.append(docstring(lines, "    "))
    _api.write_text("".join(out), encoding="utf-8")

