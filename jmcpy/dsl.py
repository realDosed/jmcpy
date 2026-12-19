"""Базовая часть языка jmcpy: значения, переменные, декораторы обработчиков.

Файлы .py с кодом JustMC импортируют всё через `from jmcpy import *`. Сами функции этого модуля
ничего не выполняют: код никогда не запускается, его разбирает компилятор (jmcpy.compiler).
Модуль нужен, чтобы файл был корректным Python, а IDE и ИИ видели сигнатуры и подсказки.
"""
from __future__ import annotations

from typing import Any, Callable, Final, Generic, Iterator, Literal, TypeVar, Union

__all__ = [
    "text", "num", "enum", "location", "vector", "item", "block", "sound", "potion", "particle", "cell", "raw",
    "localized_text",
    "array", "map", "number", "var", "any", "plural", "enum_element", "param",
    "line", "local", "game", "save", "config", "function", "process", "call", "action",
    "byte", "short", "long", "float32", "byte_array", "int_array", "long_array", "empty_list",
    # формулы (%math) и плейсхолдеры
    "sqrt", "cbrt", "root", "ceil", "floor", "sin", "cos", "sinr", "cosr", "asin", "acos", "atan2", "atanyx",
    "sign", "log", "ln", "clamp", "wrap", "PI", "E", "placeholder", "compile_time",
    "const", "Final", "inline", "Enum", "auto", "_",
]

_T = TypeVar("_T")

_Selection = Literal[
    "default", "current", "killer", "damager", "victim", "shooter", "all_players", "damager_player",
    "default_player", "killer_player", "random_player", "shooter_player", "victim_player", "default_entity",
    "random_mob", "random_entity", "all_mobs", "all_entities", "last_mob", "last_entity", "killer_entity",
    "damager_entity", "shooter_entity", "projectile", "victim_entity", "reset", "no_target",
]
_TextParsing = Literal["plain", "legacy", "minimessage", "json"]


class _Value:
    """Значение мира. При вычислениях @compile_time запоминает аргументы, чтобы записать значение в код."""

    def __init_subclass__(cls, **kw):
        super().__init_subclass__(**kw)
        init = cls.__dict__.get("__init__")
        if init is not None:
            def __init__(self, *args, _init=init, **kwargs):
                self._jm_args = (args, kwargs)
                _init(self, *args, **kwargs)
            __init__.__doc__ = init.__doc__
            cls.__init__ = __init__

    def __init__(self, *args, **kwargs):
        self.args, self.kwargs = args, kwargs
        self._jm_args = (args, kwargs)


# ---------- значения ----------

class text(_Value, str):
    """Текст с явным типом разбора. Обычная строка "..." - текст с разбором по умолчанию (plain, см. config).

    text("&aПривет", "legacy"), text("<red>Привет", "minimessage")
    """
    def __new__(cls, value: str, parsing: _TextParsing = "plain"):
        return str.__new__(cls, value)

    def __init__(self, value: str, parsing: _TextParsing = "plain"):
        super().__init__(value, parsing)


class num(_Value, float):
    """Число, заданное строкой с плейсхолдерами: num("%math(a + 1)").

    В %math(...) обычные имена переменных ищутся по порядку line -> local -> game -> save; для имени
    нестандартного или с плейсхолдерами - вложенный плейсхолдер: num("%math(%var(%player%_kills) * 2)").
    """
    def __new__(cls, value: str):
        return float.__new__(cls, 0)


class enum(_Value, str):
    """Значение-перечисление. Обычно пишется просто строкой "VALUE" в слоте-перечислении.

    enum("NORTH", facing) - значение берётся из переменной facing, "NORTH" - запасное.
    Как тип параметра функции: `mode: enum = param(elements=[enum_element("a"), enum_element("b")])`.
    """
    def __new__(cls, value: str, variable: Any = None):
        return str.__new__(cls, value)


class location(_Value):
    """Местоположение: location(x, y, z, yaw, pitch). Координаты - числа, переменные или формулы."""
    def __init__(self, x: number, y: number, z: number, yaw: number = 0, pitch: number = 0): ...


class vector(_Value):
    """Вектор: vector(x, y, z). Координаты - числа, переменные или формулы."""
    def __init__(self, x: number, y: number, z: number): ...


class item(_Value):
    """Предмет: item("diamond_sword", count=3, name={"text": "Меч", "color": "aqua"},
    lore=["строка"], enchantments={"sharpness": 5}, components={"unbreakable": {}}).

    name/lore - текстовые компоненты (строка или словарь), остальное - компоненты Minecraft в components={...}
    (префикс minecraft: можно не писать, "!damage" - удалить компонент). Типы NBT: True/False - byte 0/1,
    byte(n), short(n), long(n), float32(x), byte_array([...]), int_array([...]), long_array([...]);
    int и float Python - int и double. item("air") - пустой предмет; item(b64="H4sI...") - как хранит сервер;
    item(snbt='{Count:1b,id:"minecraft:stone"}') - старая запись предмета (так её и хранит мир).
    """
    def __init__(self, id: str = None, count: int = 1, *, name: Any = None, lore: list | None = None,
                 enchantments: dict | None = None, custom_data: dict | None = None, item_model: str | None = None,
                 max_stack_size: int | None = None, damage: int | None = None, max_damage: int | None = None,
                 components: dict | None = None, data_version: int = 4903, b64: str | None = None,
                 snbt: str | None = None): ...


class _NbtInt(int):
    """Целое NBT с явным типом (помнит запись, чтобы @compile_time вернул её как есть)."""


class _NbtFloat(float):
    pass


class _NbtList(list):
    pass


def _tagged(cls, call, args, value):
    r = cls(value)
    r._jm_call = (call, args)
    return r


def byte(value: int) -> int:
    """NBT byte (в item(...)). 0/1 можно писать как False/True."""
    return _tagged(_NbtInt, "byte", (int(value),), value)


def short(value: int) -> int:
    """NBT short (в item(...))."""
    return _tagged(_NbtInt, "short", (int(value),), value)


def long(value: int) -> int:
    """NBT long (в item(...))."""
    return _tagged(_NbtInt, "long", (int(value),), value)


def float32(value: float) -> float:
    """NBT float (в item(...)); обычное число с точкой - double."""
    return _tagged(_NbtFloat, "float32", (float(value),), value)


def byte_array(values: list) -> list:
    return _tagged(_NbtList, "byte_array", (list(values),), values)


def int_array(values: list) -> list:
    return _tagged(_NbtList, "int_array", (list(values),), values)


def long_array(values: list) -> list:
    return _tagged(_NbtList, "long_array", (list(values),), values)


def empty_list(element_type: str) -> list:
    """Пустой NBT-список с типом элементов: empty_list("string")."""
    return _tagged(_NbtList, "empty_list", (element_type,), [])


class block(_Value):
    """Блок: block("minecraft:stone")."""
    def __init__(self, block: str): ...


class sound(_Value):
    """Звук: sound("minecraft:entity.player.levelup", volume=1, pitch=1)."""
    def __init__(self, sound: str, volume: float = 1.0, pitch: float = 1.0, variation: str = "",
                 source: str = "MASTER"): ...


class potion(_Value):
    """Эффект зелья: potion("minecraft:speed", amplifier=0, duration=200). Без duration эффект бесконечный."""
    def __init__(self, potion: str, amplifier: int = 0, duration: int = -1): ...


class particle(_Value):
    """Частица: particle("FLAME", count=1, ...)."""
    def __init__(self, particle_type: str, count: int = 1, first_spread: float = 0, second_spread: float = 0,
                 x_motion: float = ..., y_motion: float = ..., z_motion: float = ..., material: str = ...,
                 color: int = ..., size: float = ..., to_color: int = ..., burst_impulse: float = ...,
                 x_offset: float = ..., y_offset: float = ..., z_offset: float = ...): ...
    """x_offset/y_offset/z_offset - старая запись движения (сервер читает её как x_motion...)."""


class cell(_Value):
    def __init__(self, cell: str, global_: bool = False, storage: str | None = None,
                 storage_path: str | None = None): ...


class localized_text(_Value):
    """Текст с переводами: localized_text({"translations": {"ru_ru": "Привет", "en_us": "Hi"}}).
    Можно и строкой JSON, как она лежит в данных."""
    def __init__(self, data: dict | str): ...


class raw(_Value):
    """Значение как есть, JSON-объектом сервера: raw({"type": "localized_text", "data": "..."})."""
    def __init__(self, json: dict): ...


class array(_Value, list):
    """Тип параметра функции - список. Как значение - прежнее имя list([...], name="...")."""
    def __init__(self, values: list = (), name: str | None = None):
        list.__init__(self, values)


class map(_Value, dict):
    """Готовый словарь: map({"a": 1}, name="..."), переменные внутри него не вычисляются.
    Обычный словарь - просто {"a": x}, пустой - {}.
    Как тип параметра функции - словарь."""
    def __init__(self, values: dict = None, name: str | None = None):
        dict.__init__(self, values or {})


# ---------- типы параметров функций ----------

number = Union[int, float, num]
"""Число (тип параметра функции)."""
var = Any
"""Параметр-ссылка: функция пишет в переданную переменную. def double(result: var, x: number)."""
any = Any
"""Любое значение (тип параметра функции)."""


class plural(Generic[_T]):
    """Параметр с несколькими значениями: armor: plural[item]."""


class enum_element(_Value):
    """Вариант параметра-перечисления: enum_element("easy", icon="base64")."""
    def __init__(self, name: str, icon: str | None = None, display_name: dict | None = None): ...


def param(default: Any = ..., *, required: bool | None = None, slot: int | None = ...,
          description_slot: int | None = ..., slots: list[int] | None = None,
          description_slots: list[int] | None = None, description: str | None = None,
          ignore_empty_values: bool | None = None, elements: list | None = None,
          default_element: str | None = None, name: str | None = None) -> Any:
    """Настройки параметра функции, когда не хватает обычного `x: тип = значение`.

    name - настоящее имя параметра, если оно не годится для Python (return, expl$keep).
    """
    return default


_: Any = None
"""Пропуск. В списке предметов - пустой слот (item("air")): expand_inventory_menu(item("stone"), _, _).
В остальных списках - пропущенный элемент: sounds=[_, sound("...")]. Слева от = - ненужный результат: x, _, z = ..."""


# ---------- переменные ----------

class _ScopeMeta(type):
    """Область переменных - и тип (`x: game`), и запись по имени (`game["x"]`, `game.x`).
    Тип результата - сама область: редактор показывает при наведении `x: game`, как у объявления."""

    def __getitem__(cls: type[_T], name: Any) -> _T: ...

    def __setitem__(cls, name: str, value: Any) -> None: ...

    def __getattr__(cls: type[_T], name: str) -> _T: ...

    def __setattr__(cls, name: str, value: Any) -> None: ...


class line(metaclass=_ScopeMeta):
    """Строчная переменная. Имя-идентификатор без объявления уже строчное: x = 1.
    Другое имя: line["имя %player%"]; объявление с другим именем: tmp: line["временное имя"]."""


class local(metaclass=_ScopeMeta):
    """Локальная переменная: local.x, local["имя %player%"] или объявление `x: local`."""


class game(metaclass=_ScopeMeta):
    """Игровая переменная: game.x, game["%player%_kills"] или объявление `x: game`."""


class save(metaclass=_ScopeMeta):
    """Сохраняемая переменная: save.x, save["монеты %player%"] или объявление `x: save`."""


# ---------- обработчики ----------

class _Event:
    """Событие-декоратор: @event.player_join или @event.player_join(position=5)."""

    def __init__(self, event_id: str):
        self.id = event_id

    def __call__(self, f=None, *, position: int | None = None, custom_data: str | None = None):
        if callable(f):
            return f
        return lambda g: g


class _Events:
    def __call__(self, event_id: str, *, position: int | None = None, custom_data: str | None = None):
        """Событие по id строкой: @event("player_join"). Удобнее: @event.player_join или @event.player.join."""
        return lambda f: f


def config(*, text: _TextParsing = "plain", custom_data: str | None = None) -> None:
    """Настройки файла. text - разбор обычных строк "..." (по умолчанию plain);
    custom_data - данные строк файла (до 256 знаков, сервер их хранит)."""


def compile_time(fn):
    """Функция, которая выполняется при сборке обычным Python (в мир не попадает).

    Её результат (число, текст, список, словарь, location(...), item(...) и т.п.) подставляется в код.
    Выполнение Python при сборке выключено по умолчанию: `python -m jmcpy compile --compile-time`.
    """
    return fn


_F = TypeVar("_F", bound=Callable)


class const(Any, Generic[_T]):
    """Постоянная: `MAX: const = 5`, с проверкой типа - `MAX: const[number] = 5`. Значение подставляется
    при сборке, переменной в мире нет. `Final` из typing - то же самое."""


def inline(fn: _F) -> _F:
    """Функция, тело которой подставляется на место вызова: отдельной функции в мире нет.

    Всё, что известно при сборке, считается сразу: предмет, собранный действиями в такой функции,
    попадает в код готовым. Вызывать саму себя и возвращаться из середины цикла она не может.
    """
    return fn


class _EnumMeta(type):
    def __iter__(cls) -> Iterator[Any]: ...

    def __len__(cls) -> int: ...

    def __getitem__(cls, name: Any) -> Any: ...

    def __contains__(cls, value: Any) -> bool: ...


class Enum(metaclass=_EnumMeta):
    """Перечисление: `class Guns(Enum):` и члены `PISTOL = Gun("Пистолет", 5)`.

    Члены подставляются при сборке: `Guns.PISTOL.damage`, `Guns.PISTOL.shoot()`, `Guns["PISTOL"]`,
    `for gun in Guns`. Значение - число, текст, предмет, объект класса; `auto()` - номер по порядку.
    """


def auto() -> int:
    """Номер члена перечисления по порядку: 1, 2, 3 ..."""
    return 0


def function(name: Any = None, *, position: int | None = None, hidden: bool = False,
             description: list | None = None, icon: item | None = None, custom_data: str | None = None,
             extra: dict | None = None):
    """Функция. Без декоратора любая def - функция; декоратор нужен для имени не-идентификатора и настроек."""
    if callable(name):
        return name
    return lambda f: f


def process(name: Any = None, *, position: int | None = None, hidden: bool = False,
            description: list | None = None, icon: item | None = None, custom_data: str | None = None,
            extra: dict | None = None):
    """Процесс (параллельная функция): @process. Запуск: proc(x=1), с настройками - call(proc(x=1), ...).
    В call(process("имя", x=1)) - процесс по имени-значению."""
    if callable(name):
        return name
    return lambda f: f


def call(target: Any, *, target_mode: Literal["CURRENT_TARGET", "CURRENT_SELECTION", "NO_TARGET",
         "FOR_EACH_IN_SELECTION"] | None = None,
         local_variables_mode: Literal["DONT_COPY", "COPY", "SHARE"] | None = None,
         select: _Selection | None = None, **args: Any) -> None:
    """Вызов с уточнениями. Обычно функция и процесс вызываются по имени: f(a=1), p(a=1).

    call(p(a=1), target_mode=..., local_variables_mode=..., select=...) - запуск процесса с настройками.
    call("Имя %var(x)", a=1) - вызов функции по имени-значению.
    call(process("Имя %var(x)", a=1), ...) - запуск процесса по имени-значению.
    """


def action(action_id: str, *, select: _Selection | None = None, _inverted: bool = False,
           _conditional: Any = None, **args: Any) -> Any:
    """Любое действие по id с аргументами как есть. Запасная форма для того, что не выражается иначе."""


# ---------- формулы ----------
# Выражение с + - * / // % ** и этими функциями становится формулой сервера %math(...): x = a * 2 + floor(b / 3),
# f"{a + 1}". abs, round, min, max, pow - встроенные имена Python, работают так же. Имя переменной внутри формулы
# ищется по порядку line -> local -> game -> save; game["x"] - именно игровая. and/or/not - && || !,
# a if c else b - c ? a : b, ^ - исключающее или, сравнения дают 1 или 0.

def sqrt(x: float) -> float:
    """Квадратный корень."""
    return x


def cbrt(x: float) -> float:
    """Кубический корень."""
    return x


def root(x: float, n: float) -> float:
    """Корень степени n."""
    return x


def ceil(x: float, digits: int = 0) -> float:
    """Округление вверх до digits знаков после точки."""
    return x


def floor(x: float, digits: int = 0) -> float:
    """Округление вниз до digits знаков после точки."""
    return x


def sin(deg: float) -> float:
    """Синус угла в градусах."""
    return deg


def cos(deg: float) -> float:
    """Косинус угла в градусах."""
    return deg


def sinr(rad: float) -> float:
    """Синус угла в радианах."""
    return rad


def cosr(rad: float) -> float:
    """Косинус угла в радианах."""
    return rad


def asin(x: float) -> float:
    """Арксинус, радианы."""
    return x


def acos(x: float) -> float:
    """Арккосинус, радианы."""
    return x


def atan2(y: float, x: float) -> float:
    """Угол точки (x, y), радианы."""
    return y


atanyx = atan2


def sign(x: float) -> float:
    """-1, 0 или 1."""
    return x


def log(base: float, x: float) -> float:
    """Логарифм x по основанию base."""
    return x


def ln(x: float) -> float:
    """Натуральный логарифм."""
    return x


def clamp(x: float, low: float, high: float) -> float:
    """x в пределах [low, high]."""
    return x


def wrap(x: float, low: float, high: float) -> float:
    """x, зацикленный в [low, high)."""
    return x


PI: float = 3.141592653589793
"""Число пи (в формуле - константа PI сервера)."""
E: float = 2.718281828459045
"""Число e (в формуле - константа E сервера)."""


class _Placeholders:
    """Простые плейсхолдеры как значения внутри формулы: floor(placeholder.random * 10).
    В обычном тексте пишите их как есть: "Привет, %player%"."""
    player: Final = "%player%"
    player_uuid: Final = "%player_uuid%"
    entity: Final = "%entity%"
    entity_uuid: Final = "%entity_uuid%"
    victim: Final = "%victim%"
    victim_uuid: Final = "%victim_uuid%"
    damager: Final = "%damager%"
    damager_uuid: Final = "%damager_uuid%"
    shooter: Final = "%shooter%"
    shooter_uuid: Final = "%shooter_uuid%"
    killer: Final = "%killer%"
    killer_uuid: Final = "%killer_uuid%"
    selected: Final = "%selected%"
    selected_uuid: Final = "%selected_uuid%"
    display_name: Final = "%display_name%"
    uuid: Final = "%uuid%"
    space: Final = "%space%"
    empty: Final = "%empty%"
    player_amount: Final = "%player_amount%"
    entity_count: Final = "%entity_count%"
    entity_amount: Final = "%entity_amount%"
    global_online: Final = "%global_online%"
    online: Final = "%online%"
    time: Final = "%time%"
    worlds: Final = "%worlds%"
    damage: Final = "%damage%"
    random: Final = "%random%"
    random_uuid: Final = "%random_uuid%"

    def __call__(self, raw: str) -> str:
        """Сырой вид: placeholder("%random%")."""
        return raw


placeholder = _Placeholders()
