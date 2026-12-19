"""Данные о действиях, событиях и игровых значениях JustMC (из justmc-assets) и их имена в Python."""
from __future__ import annotations

import json
import keyword
import unicodedata
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"

# Префикс id действия -> класс в Python. Порядок важен: if_player_ раньше player_.
PREFIXES = [
    ("if_player_", "player"),
    ("player_", "player"),
    ("if_entity_", "entity"),
    ("entity_", "entity"),
    ("if_game_", "world"),
    ("game_", "world"),
    ("if_variable_", "variable"),
    ("set_variable_", "variable"),
    ("select_", "select"),
    ("repeat_", "repeat"),
    ("controller_", "controller"),
    ("control_", "code"),
]
OBJECT_CLASS = {
    "player": "player", "entity": "entity", "world": "world", "variable": "variable",
    "select": "select", "repeat": "repeat", "controller": "controller", "code": "code",
}
CLASSES = ["player", "entity", "world", "variable", "select", "repeat", "controller", "code"]

# Действия со своим синтаксисом.
SPECIAL = {"call_function", "start_process", "else"}

SCOPES = ["line", "local", "game", "save"]
TEXT_PARSINGS = ["plain", "legacy", "minimessage", "json"]

# Конструкторы значений и типы параметров.
CONSTRUCTORS = {"text", "num", "enum", "location", "vector", "item", "block", "sound", "particle", "potion",
                "cell", "raw", "array", "list", "map", "enum_element", "localized_text"}
TYPES = {"number", "var", "any", "plural"}
DSL_FUNCS = {"event", "function", "process", "call", "action", "config", "param", "enums", "compile_time",
             "const", "Final", "inline", "Enum", "auto",
             "byte", "short", "long", "float32", "byte_array", "int_array", "long_array", "empty_list"}

# Имена, которые переменная не может носить без line["..."]: области видимости и пустое место.
RESERVED = {"line", "local", "game", "save", "_", "True", "False", "None"}
# Имена верхнего уровня файла (def, объявления `x: game`): не должны закрывать имена библиотеки.
MATH_NAMES = {"abs", "sqrt", "cbrt", "root", "ceil", "floor", "sin", "cos", "sinr", "cosr", "asin", "acos", "atan2",
              "atanyx", "sign", "round", "pow", "min", "max", "log", "ln", "clamp", "wrap", "len", "placeholder"}
RESERVED_GLOBAL = RESERVED | set(CLASSES) | {"value", "target"} | CONSTRUCTORS | TYPES | DSL_FUNCS | MATH_NAMES | {"jmcpy"}


def py_ident(name: str) -> bool:
    """Имя, которое Python прочитает как есть: идентификатор, не слово языка и не меняется при NFKC
    (Python приводит имена к NFKC: широкая `ｘ` стала бы `x` - другой переменной)."""
    return name.isidentifier() and not keyword.iskeyword(name) and unicodedata.normalize("NFKC", name) == name


def method_name(s: str) -> str:
    return s + "_" if keyword.iskeyword(s) or not s.isidentifier() else s


@dataclass
class Arg:
    id: str
    type: str
    plural: bool
    default: object
    enum: list | None = None
    raw: dict = field(default_factory=dict, repr=False)


@dataclass
class Action:
    id: str
    cls: str
    method: str
    object: str
    category: str
    kind: str  # basic | container | basic_with_conditional | container_with_conditional
    args: list[Arg]
    returns: list[str]
    raw: dict = field(repr=False, default_factory=dict)

    group: str | None = None  # группа внутри пространства: player.communication.send_message

    @property
    def is_condition(self) -> bool:
        return self.category.startswith("if_")

    @property
    def is_container(self) -> bool:
        return self.kind.startswith("container")

    @property
    def is_repeat(self) -> bool:
        return self.category == "repeat"

    @property
    def with_conditional(self) -> bool:
        return self.kind.endswith("with_conditional")

    def arg(self, name: str) -> Arg | None:
        for a in self.args:
            if a.id == name:
                return a
        return None


class Meta:
    def __init__(self):
        raw_actions = json.loads((DATA / "actions.json").read_text(encoding="utf-8"))
        self.actions: dict[str, Action] = {}
        self.by_py: dict[tuple[str, str], Action] = {}
        for r in raw_actions:
            aid = r["id"]
            cls = method = None
            for p, c in PREFIXES:
                if aid.startswith(p):
                    cls, method = c, aid[len(p):]
                    break
            if cls is None:
                cls, method = OBJECT_CLASS.get(r["object"], "code"), aid
            method = method_name(method)
            args = []
            for g in r["args"]:
                en = None
                if g["type"] == "enum":
                    en = [e["enum"] if isinstance(e, dict) else e for e in g.get("values", [])]
                args.append(Arg(g["id"], g["type"], g.get("plural", False), g.get("defaultValue"), en, g))
            act = Action(aid, cls, method, r["object"], r["category"], r["type"], args,
                         [x["id"] for x in r.get("returns", [])], r)
            self.actions[aid] = act
            if aid not in SPECIAL:
                self.by_py[(cls, method)] = act
        self.events = {e["id"]: e for e in json.loads((DATA / "events.json").read_text(encoding="utf-8"))}
        self.values = {v["id"]: v for v in json.loads((DATA / "values.json").read_text(encoding="utf-8"))}
        self.value_py = {method_name(k): k for k in self.values}
        self._groups()

    def _groups(self):
        """Группы для поиска: подкатегории действий, категории событий и значений."""
        for cls in CLASSES:
            acts = [a for a in self.by_py.values() if a.cls == cls]
            names = {a.method for a in acts}
            raw = {}
            for a in acts:
                sub = a.raw.get("subcategory")
                if a.is_condition:
                    raw[a.id] = f"if_{sub}" if sub else "conditions"
                else:
                    raw[a.id] = sub or "other"
            if len(set(raw.values())) < 2:
                continue
            for a in acts:
                g = method_name(raw[a.id])
                a.group = g + "_group" if g in names else g
        # перечисления аргументов: enums.merging.SPACES (объединение вариантов по id аргумента)
        self.enums: dict[str, dict[str, str]] = {}  # имя в Python -> {вариант: id действия с описанием}
        self.enum_arg_py: dict[str, str] = {}  # id аргумента -> имя в Python
        for a in self.actions.values():
            for g in a.args:
                if g.enum:
                    py = method_name(g.id)
                    self.enum_arg_py[g.id] = py
                    d = self.enums.setdefault(py, {})
                    for e in g.enum:
                        d.setdefault(e, a.id)
        # события: event.player.join - категория и id без её префикса
        self.event_groups: dict[str, dict[str, str]] = {}
        for eid, e in self.events.items():
            cat = e.get("category") or "other"
            short = eid[len(cat) + 1:] if eid.startswith(cat + "_") else eid
            g = self.event_groups.setdefault(cat, {})
            g[method_name(short) if method_name(short) not in g else method_name(eid)] = eid
        # значения: value.statistic.current_health()
        self.value_groups: dict[str, dict[str, str]] = {}
        for vid, v in self.values.items():
            cat = v.get("category") or "other"
            g = cat + "_group" if cat in self.values else cat
            self.value_groups.setdefault(method_name(g), {})[method_name(vid)] = vid
        ru = DATA / "ru.json"
        self.ru: dict[str, str] = json.loads(ru.read_text(encoding="utf-8")) if ru.exists() else {}
        # цели (выборки): target.killer_player
        names = {k.split(".")[1] for k in self.ru if k.startswith("selection.") and k.endswith(".name")}
        self.targets: list[str] = sorted(names | {"default"})


@lru_cache(maxsize=1)
def meta() -> Meta:
    return Meta()
