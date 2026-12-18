"""Генерирует справочник docs/: действия по разделам, события, игровые значения, перечисления.

    python tools/gen_docs.py        # из jmcpy/data (python -m jmcpy update делает это сам, если есть docs/)

Пример у каждого действия собирается компилятором при генерации: в справочник попадает только то,
что действительно даёт это действие.
"""
from __future__ import annotations

import re
from pathlib import Path

from .meta import CLASSES, method_name, meta, py_ident

DOCS = Path(__file__).resolve().parent.parent / "docs"

PAGES = [  # (файл, заголовок в навигации)
    ("README.md", "Документация"),
    ("guide.md", "Язык"),
    ("actions/README.md", "Действия"),
    ("events.md", "События"),
    ("values.md", "Игровые значения"),
    ("enums.md", "Перечисления"),
    ("placeholders.md", "Плейсхолдеры"),
]
CLASS_PAGE = {  # класс -> (файл, заголовок)
    "player": ("player.md", "Игрок"),
    "entity": ("entity.md", "Сущность"),
    "world": ("world.md", "Мир"),
    "variable": ("variable.md", "Переменные"),
    "select": ("select.md", "Выборка"),
    "repeat": ("repeat.md", "Повторения"),
    "controller": ("controller.md", "Контроллер"),
    "code": ("code.md", "Код"),
}
TYPE_RU = {
    "text": "текст", "number": "число", "location": "местоположение", "vector": "вектор", "item": "предмет",
    "block": "блок", "sound": "звук", "particle": "частица", "potion": "зелье", "array": "список",
    "map": "словарь", "any": "любое", "variable": "переменная", "enum": "вариант", "cell": "ячейка",
}
SAMPLE = {
    "text": '"Привет"', "number": "1", "location": "location(0, 64, 0)", "vector": "vector(0, 1, 0)",
    "item": 'item("stone")', "block": 'block("minecraft:stone")',
    "sound": 'sound("minecraft:entity.experience_orb.pickup")', "particle": 'particle("FLAME")',
    "potion": 'potion("minecraft:speed", duration=100)', "array": "[1, 2]", "map": '{"a": 1}',
    "any": '"Привет"', "variable": "x", "cell": 'cell("ячейка")',
}
HEAD = "from jmcpy import *\n@event.player_join\ndef _doc():\n"
# Цели, которые имеют смысл у действий игрока и сущности (остальные - в values.md)
PLAYER_TARGETS = ["current", "default_player", "killer_player", "damager_player", "shooter_player", "victim_player",
                  "random_player", "all_players"]
ENTITY_TARGETS = ["current", "default_entity", "killer_entity", "damager_entity", "shooter_entity", "victim_entity",
                  "projectile", "last_entity", "random_entity", "all_entities", "all_mobs"]


# ---------- текст ----------

def clean(s: str | None) -> str:
    if not s:
        return ""
    s = re.sub(r"§.", "", s).replace("\\n", "\n")
    return s.strip()


def cell_text(s: str | None) -> str:
    """Текст для ячейки таблицы: без переводов строк и вертикальной черты."""
    return clean(s).replace("|", "\\|").replace("\n", "<br>")


def slug(heading: str) -> str:
    """Якорь заголовка как у GitHub: нижний регистр, без знаков, пробелы -> дефис."""
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


class Anchors:
    """Якоря одной страницы: повторный заголовок получает -1, -2 (как у GitHub)."""

    def __init__(self):
        self.seen: dict[str, int] = {}

    def __call__(self, heading: str) -> str:
        base = slug(heading)
        n = self.seen.get(base, 0)
        self.seen[base] = n + 1
        return base if n == 0 else f"{base}-{n}"


def nav(depth: int, current: str) -> str:
    up = "../" * depth
    parts = []
    for f, title in PAGES:
        parts.append(f"**{title}**" if f == current else f"[{title}]({up}{f})")
    return " · ".join(parts)


def class_nav(current: str | None) -> str:
    parts = ["**Все действия**" if current is None else "[Все действия](README.md)"]
    for cls in CLASSES:
        f, title = CLASS_PAGE[cls]
        parts.append(f"**{title}**" if cls == current else f"[{title}]({f})")
    return " · ".join(parts)


# ---------- примеры ----------

def _compiles_to(src: str, aid: str) -> bool:
    from .compiler import CompileError, compile_source
    try:
        data = compile_source(HEAD + "".join("    " + ln + "\n" for ln in src.splitlines()), "<docs>")
    except (CompileError, SyntaxError, ValueError, TypeError, KeyError):
        return False

    def walk(ops):
        for o in ops:
            if o.get("action") == aid or (o.get("conditional") or {}).get("action") == aid:
                return True
            if walk(o.get("operations", [])):
                return True
        return False

    return any(walk(h.get("operations", [])) for h in data.get("handlers", []))


def _arg_sample(m, a, g) -> str:
    if g.type == "enum" and g.enum:
        py = m.enum_arg_py.get(g.id, method_name(g.id))
        e = g.enum[0]
        return f"enums.{py}.{e}" if py_ident(e) else repr(e)
    return SAMPLE.get(g.type, "1")


def _ret_names(a) -> list[str]:
    if len(a.returns) == 1:
        return ["x"]
    out = []
    for i, r in enumerate(a.returns):
        n = r if py_ident(r) and r not in ("line", "local", "game", "save", "value", "variable") else f"x{i + 1}"
        out.append(n)
    return out


def example(m, a) -> str | None:
    """Пример вызова, который собирается в это действие; None - не подобрался."""
    path = f"{a.cls}.{a.group}.{a.method}" if a.group else f"{a.cls}.{a.method}"  # как пишет декомпилятор
    inputs = [g for g in a.args if g.id not in a.returns]
    arg_sets = []
    if inputs:
        one = _arg_sample(m, a, inputs[0])
        if inputs[0].plural and inputs[0].type != "enum":
            arg_sets.append(one + ", " + ("2" if one == "1" else one))  # несколько значений - через запятую
        arg_sets.append(one)
    arg_sets.append("")
    rets = _ret_names(a)
    cond_inner = "entity.is_mob()" if a.cls == "select" and "player" not in a.method else "player.is_sneaking()"
    for args in arg_sets:
        cands = []
        if a.with_conditional:
            ca = (cond_inner + (", " + args if args else "")) if inputs and inputs[0].type != "enum" else cond_inner
            call = f"{path}({ca})"
        else:
            call = f"{path}({args})"
        if a.is_condition:
            cands.append(f"if {call}:\n    player.send_message(\"Да\")")
        elif a.is_repeat and a.with_conditional and not rets:
            cands.append(f"while {cond_inner}:\n    code.wait(1)")  # while условие: - это repeat_while
        elif a.is_repeat:
            if len(rets) > 1:
                cands.append(f"for {', '.join(rets)} in {call}:\n    code.wait(1)")
            cands.append(f"for {rets[0] if rets else '_'} in {call}:\n    code.wait(1)")
        elif a.is_container:
            if rets:
                cands.append(f"with {call} as {rets[0]}:\n    player.send_message(\"Внутри\")")
            cands.append(f"with {call}:\n    player.send_message(\"Внутри\")")
        elif rets:
            cands.append(f"{', '.join(rets)} = {call}")
        else:
            cands.append(call)
        for c in cands:
            if _compiles_to(c, a.id):
                return c
    return None


# ---------- действия ----------

def group_title(m, a) -> tuple[str, str]:
    from .gen_api import group_title as gt
    t, d = gt(m, a)
    return t or "Прочее", d or ""


def action_block(m, a) -> list[str]:
    key = f"action.{a.id}"
    name = clean(m.ru.get(f"{key}.name")) or a.id
    desc = clean(m.ru.get(f"{key}.description"))
    head = f"#### `{a.cls}.{a.method}`"
    out = [head, ""]
    first, *rest = (desc.split("\n") if desc else [""])
    out.append(f"**{name}**" + (f" - {first}" if first else ""))
    out.append("")
    extra = [r for r in rest if r.strip()]
    for k in sorted(k for k in m.ru if k.startswith(f"{key}.additional_information.")):
        extra.append(clean(m.ru[k]))
    ww = [clean(m.ru[k]) for k in sorted(m.ru) if k.startswith(f"{key}.work_with.")]
    if ww:
        extra.append("Работает с: " + ", ".join(ww))
    for e in extra:
        out.append(f"- {e}")
    if extra:
        out.append("")
    ex = example(m, a)
    if ex:
        out += ["```python", ex, "```", ""]
    alt = []
    if a.group:
        alt.append(f"`{a.cls}.{a.method}` (краткая)")
    alt.append(f'`action("{a.id}", ...)`')
    out.append("Другие формы записи: " + " · ".join(alt) + ".")
    out.append("")
    rows = []
    for g in a.args:
        an = cell_text(m.ru.get(f"{key}.argument.{g.id}.name"))
        kind = TYPE_RU.get(g.type, g.type)
        if g.plural:
            n = len(g.raw.get("valueSlots") or [])
            kind += f", до {n}" if n else ", несколько"
        if g.id in a.returns:
            kind = "результат: " + kind
        if g.enum:
            py = m.enum_arg_py.get(g.id, method_name(g.id))
            vs = []
            for e in g.enum:
                en = cell_text(m.ru.get(f"{key}.argument.{g.id}.enum.{e.lower()}.name"))
                vs.append(f"`{e}` {en}".rstrip())
            an = (an + ":<br>" if an else "") + "<br>".join(vs)
            kind = f"[вариант](../enums.md#{slug('enums.' + py)})"
        default = g.default
        if g.enum and isinstance(default, str) and default:
            an += f"<br>по умолчанию `{default}`"
        rows.append(f"| `{method_name(g.id)}` | {kind} | {an} |")
    if rows:
        out += ["| Аргумент | Тип | Описание |", "|:--|:--|:--|", *rows, ""]
    return out


def class_page(m, cls) -> str:
    f, title = CLASS_PAGE[cls]
    acts = sorted((a for a in m.by_py.values() if a.cls == cls),
                  key=lambda a: (a.is_condition, clean(m.ru.get(f"action.{a.id}.name")) or a.id))
    out = [f"# {title}", "", nav(1, "actions/README.md"), "", class_nav(cls), ""]
    if cls in ("player", "entity"):
        ts = PLAYER_TARGETS if cls == "player" else ENTITY_TARGETS
        out += ["**Цели** (`select=`): " + " · ".join(f"`target.{t}`" for t in ts), ""]
    sections: dict[tuple[bool, str], list] = {}
    for a in acts:
        t, _d = group_title(m, a)
        sections.setdefault((a.is_condition, t), []).append(a)
    kinds = [(False, "Действия"), (True, "Условия")]
    anchor = Anchors()
    anchor("Содержание")
    toc, body = [], []
    for cond, ktitle in kinds:
        groups = sorted(((t, ga) for (c, t), ga in sections.items() if c == cond),
                        key=lambda tg: (tg[0].startswith("Проч"), tg[0]))
        if not groups:
            continue
        body += [f"## {ktitle}", ""]
        toc.append(f"- [{ktitle}](#{anchor(ktitle)}) - {sum(len(ga) for _, ga in groups)}")
        flat = len(groups) == 1  # одна группа - без лишнего уровня
        for t, ga in groups:
            if not flat:
                body += [f"### {t}", ""]
                toc.append(f"  - [{t}](#{anchor(t)}) - {len(ga)}")
                _, d = group_title(m, ga[0])
                if d:
                    body += [clean(d), ""]
            for a in ga:
                anchor(f"{a.cls}.{a.method}")
                body += action_block(m, a)
    out += ["## Содержание", "", *toc, "", *body]
    return "\n".join(out).rstrip() + "\n"


def actions_index(m) -> str:
    out = ["# Действия", "", nav(1, "actions/README.md"), "", class_nav(None), "",
           "Имя действия в jmcpy состоит из раздела и идентификатора без префикса: `player_send_message` →",
           "`player.send_message`, `if_player_is_sneaking` → `player.is_sneaking`, `game_set_block` →",
           "`world.set_block`, `set_variable_add` → `variable.add`. Первый аргумент передаётся по позиции,",
           "остальные - по имени, цель - параметром `select`.", "",
           "| Раздел | Действий | Условий |", "|:--|--:|--:|"]
    for cls in CLASSES:
        f, title = CLASS_PAGE[cls]
        acts = [a for a in m.by_py.values() if a.cls == cls]
        n_c = sum(a.is_condition for a in acts)
        out.append(f"| [{title}]({f}) (`{cls}`) | {len(acts) - n_c} | {n_c or '-'} |")
    out += ["", "## Цели", "",
            "Цель действия задаётся параметром `select=target.killer_player` (допустима строка",
            "`select=\"killer_player\"`), для целого блока - `with target.killer_player:`. Без параметра действие",
            "выполняется для цели события.", "",
            "| Цель | Название | Описание |", "|:--|:--|:--|"]
    for t in m.targets:
        if t == "default":
            out.append("| `target.default` | По умолчанию | Цель события. |")
            continue
        out.append(f"| `target.{t}` | {cell_text(m.ru.get(f'selection.{t}.name'))} | "
                   f"{cell_text(m.ru.get(f'selection.{t}.description'))} |")
    out += ["", "## Указатель по названиям", "", "| Название | jmcpy | Раздел |", "|:--|:--|:--|"]
    rows = []
    for a in m.by_py.values():
        name = clean(m.ru.get(f"action.{a.id}.name")) or a.id
        f, title = CLASS_PAGE[a.cls]
        h = f"{a.cls}.{a.method}"
        rows.append((name.lower(), h, f"| {cell_text(name)} | [`{h}`]({f}#{slug(h)}) | {title} |"))
    out += [r for _, _, r in sorted(rows)]
    return "\n".join(out) + "\n"


# ---------- события, значения, перечисления ----------

def events_page(m) -> str:
    out = ["# События", "", nav(0, "events.md"), "",
           "```python", "@event.player.join          # по категориям; короче: @event.player_join",
           "def on_join():", '    player.send_message("Привет, %player%!")', "```", "",
           "Настройки строки задаются аргументами декоратора: `@event.player_join(position=3)`. Событие, которого",
           "нет в данных, записывается как `@event(\"id\")`. Отменяемое событие отменяется действием",
           "`world.cancel_event()`.", "",
           "## Содержание", ""]
    order = ["player", "entity", "world"]
    cats = sorted(m.event_groups, key=lambda c: (order.index(c) if c in order else len(order), c))
    titles = {c: clean(m.ru.get(f"category.{c}_event.name")) or c for c in cats}
    anchor = Anchors()
    anchor("Содержание")
    for c in cats:
        out.append(f"- [{titles[c]}](#{anchor(titles[c])}) (`event.{c}`) - {len(m.event_groups[c])}")
    out.append("")
    for c in cats:
        out += [f"## {titles[c]}", "", "| Событие | Краткая форма | Название | Описание |", "|:--|:--|:--|:--|"]
        for py, eid in sorted(m.event_groups[c].items(), key=lambda kv: clean(m.ru.get(f"trigger.{kv[1]}.name"))):
            e = m.events[eid]
            name = cell_text(m.ru.get(f"trigger.{eid}.name"))
            desc = cell_text(m.ru.get(f"trigger.{eid}.description"))
            if e.get("cancellable"):
                desc += " Отменяемое."
            out.append(f"| `@event.{c}.{py}` | `@event.{method_name(eid)}` | {name} | {desc.strip()} |")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def values_page(m) -> str:
    out = ["# Игровые значения", "", nav(0, "values.md"), "",
           "```python", "@event.player_join", "def on_join():",
           "    hp = value.current_health()                                # или value.statistic.current_health()",
           "    killer_hp = value.current_health(select=target.killer_entity)",
           '    player.send_message(f"Здоровье: {value.current_health()}")', "```", "",
           "Значение с параметром `select` берётся у указанной цели, без него - у цели события. Значение, которого",
           "нет в данных, записывается как `value(\"id\", select=\"default\")`.", "", "## Содержание", ""]
    groups = sorted(m.value_groups.items())
    def gtitle(g, ids):
        cat = m.values[next(iter(ids.values()))]["category"]
        return clean(m.ru.get(f"menu.game_values.{cat}.title")) or cat
    anchor = Anchors()
    anchor("Содержание")
    for g, ids in groups:
        t = gtitle(g, ids)
        out.append(f"- [{t}](#{anchor(t)}) (`value.{g}`) - {len(ids)}")
    out.append("")
    for g, ids in groups:
        t = gtitle(g, ids)
        cat = m.values[next(iter(ids.values()))]["category"]
        out += [f"## {t}", ""]
        d = clean(m.ru.get(f"menu.game_values.{cat}.description"))
        if d:
            out += [d, ""]
        out += ["| Значение | Название | Тип | Описание |", "|:--|:--|:--|:--|"]
        for py, vid in sorted(ids.items(), key=lambda kv: clean(m.ru.get(f"game_value.{kv[1]}.name"))):
            v = m.values[vid]
            sel = "select=..." if v.get("selector") is not None else ""
            desc = cell_text(m.ru.get(f"game_value.{vid}.description"))
            if v.get("worksWith"):
                desc += "<br>Работает с: " + ", ".join(v["worksWith"])
            out.append(f"| `value.{py}({sel})` | {cell_text(m.ru.get(f'game_value.{vid}.name'))} | "
                       f"{TYPE_RU.get(v.get('type'), v.get('type') or '')} | {desc} |")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def enums_page(m) -> str:
    out = ["# Перечисления", "", nav(0, "enums.md"), "",
           "Вариант аргумента записывается как `enums.<аргумент>.<ВАРИАНТ>` (с подсказками редактора) или строкой.", "",
           "```python", "@event.player_join", "def on_join():",
           '    player.send_message("Привет", merging=enums.merging.SPACES)',
           '    player.send_message("Привет", merging="SPACES")          # то же самое', "```", "",
           "Группа названа по идентификатору аргумента и объединяет варианты всех действий с таким аргументом.",
           "Конкретное действие принимает только свои варианты; они перечислены в справочнике действий.", ""]
    users: dict[str, list] = {}
    for a in m.by_py.values():
        for g in a.args:
            if g.enum:
                users.setdefault(m.enum_arg_py.get(g.id, method_name(g.id)), []).append((a, g))
    for py in sorted(m.enums):
        out += [f"## `enums.{py}`", ""]
        us = sorted(users.get(py, []), key=lambda ag: (ag[0].cls, ag[0].method))
        if us:
            links = []
            for a, _ in us[:20]:
                f, _t = CLASS_PAGE[a.cls]
                h = f"{a.cls}.{a.method}"
                links.append(f"[`{h}`](actions/{f}#{slug(h)})")
            more = f" и ещё {len(us) - 20}" if len(us) > 20 else ""
            out += ["Используется в: " + ", ".join(links) + more, ""]
        out += ["| Вариант | Название |", "|:--|:--|"]
        for e, aid in m.enums[py].items():
            act = m.actions[aid]
            gid = next(g.id for g in act.args if method_name(g.id) == py or m.enum_arg_py.get(g.id) == py)
            en = cell_text(m.ru.get(f"action.{aid}.argument.{gid}.enum.{e.lower()}.name"))
            out.append(f"| `{e}` | {en} |")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def render() -> dict[Path, str]:
    """-> {путь: текст} всех генерируемых страниц."""
    meta.cache_clear()
    m = meta()
    pages = {DOCS / "actions" / "README.md": actions_index(m)}
    for cls in CLASSES:
        pages[DOCS / "actions" / CLASS_PAGE[cls][0]] = class_page(m, cls)
    pages[DOCS / "events.md"] = events_page(m)
    pages[DOCS / "values.md"] = values_page(m)
    pages[DOCS / "enums.md"] = enums_page(m)
    return pages


def gen() -> list[Path]:
    pages = render()
    for p, text in pages.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")
    return list(pages)
