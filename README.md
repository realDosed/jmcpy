# jmcpy - JustMC на Python

Компилятор и декомпилятор кода JustMC Creative+ (JSON из `/editor download`) в обычный Python.

- **Настоящий Python.** Файл разбирается `ast`, импортируется (`from jmcpy import *`), IDE и ИИ видят сигнатуры
  и описания по-русски всех действий, событий, игровых значений и вариантов перечислений - с группами по категориям,
  как в меню `/dev` (`jmcpy/api.py`).
- **1 в 1.** JSON → `.py` → JSON даёт тот же код по смыслу; `.py` → JSON → `.py` - тот же текст.
  Ничего не теряется: то, чего нет в данных или что не выражается красиво, пишется сырой формой.
- **Удобно:** f-строки и формулы, `and`/`or`, `return` значения, списки и словари, циклы
  `range`/`enumerate`/`.items()`, классы, цели `target.*`, разрезка длинных строк, исходник с комментариями в мире,
  оптимизатор.
- **Всё в snake_case.** Без зависимостей, Python 3.15+.

Установка: `git clone https://github.com/realDosed/jmcpy`, затем `pip install .` в папке проекта (или `pip install -e .` для правки). После неё есть команда `jmcpy`
(то же, что `python -m jmcpy`). Лицензия - MIT (`LICENSE`).

Вдохновлено компиляторами Xero, JMCC, JMKC и justmc-jvm.

```bash
python -m jmcpy decompile world.json -o world.py          # одним файлом (изменённый .py не затрёт без -f)
python -m jmcpy decompile world.json --split -o папка     # по файлам, как в студии
python -m jmcpy compile world.py|папка -o world.json [--pretty] [-O] [--no-source] [--compile-time]
python -m jmcpy optimize world.json                       # убрать лишние блоки в готовом JSON
python -m jmcpy roundtrip world.json [--split]            # проверить JSON -> py -> JSON
python -m jmcpy update [--check]                          # обновить данные действий/событий и api.py
```

Коды выхода: 0 - успех, 1 - ошибка сборки/чтения или расхождение в `roundtrip` (у `update --check` - есть
обновление), 2 - неверные аргументы или ошибка `update`.

Примеры - в [examples/](examples): `hello.py` (основы), `shop.py` (списки, словари, циклы, `return`),
`classes.py` (классы), `survival.py` (большой пример), `compile_time.py` (вычисления при сборке, нужен
`--compile-time`), `arena/` (проект из нескольких файлов).

## Пример

```python
from jmcpy import *

START_COINS = 10                  # постоянная: подставляется при сборке

coins: save                       # сохранённая переменная

@event.player_join                # или @event.player.join
def on_join():
    msg = "Привет, %player%!"     # строчная переменная, текст plain
    player.send_message(msg)
    if coins < START_COINS:
        coins += START_COINS
        player.give_items(item("diamond_sword", name="&bМеч героя", lore=["&7Первая строка"],
                               enchantments={"sharpness": 5}))
    elif coins >= 1000 and value.player_count() > 1:
        player.send_message("Богач!", merging=enums.merging.SPACES, select=target.all_players)
    else:
        player.send_message(text("&aС возвращением", "legacy"))
    bonus = coins * 2 + 1                                          # формула -> %math
    player.send_message(f"Монет: {coins}, удвоено: {double(bonus)}")
    give_kit(3)
    start(ticker(msg="Готовься"), local_variables_mode="COPY")

def give_kit(amount: number = 1):
    for _ in range(amount):
        player.give_items(item("apple", count=5))

def double(x: number):
    return x * 2

@process
def ticker(msg: text):
    while player.is_sneaking():
        player.send_action_bar(msg)
        code.wait(1)
```

## Поиск нужного

| Что | Короткая форма | По группам (подсказки IDE) | Сырая форма (нет в данных) |
|:--|:--|:--|:--|
| действие | `player.send_message(...)` | `player.communication.send_message(...)` | `action("player_send_message", messages=[...])` |
| условие | `player.is_sneaking()` | `player.if_toggleable.is_sneaking()` | `with action("if_...", ...):` |
| событие | `@event.player_join` | `@event.player.join` | `@event("player_join")` |
| игровое значение | `value.location()` | `value.location_group.location()` | `value("location", select="default")` |
| вариант перечисления | `enums.merging.SPACES` | - | `"SPACES"` |

Пространства действий: `player`, `entity`, `world` (действия игры), `variable`, `select`, `repeat`, `controller`, `code`.
Имя действия - id без префикса: `player_send_message` → `player.send_message`, `if_player_is_sneaking` →
`player.is_sneaking`, `game_set_block` → `world.set_block`, `set_variable_add` → `variable.add`.
Наведи на любое имя - описание, аргументы и варианты по-русски.

## Синтаксис

### Обработчики

| JustMC | Python |
|:--|:--|
| событие | `@event.player_join` + `def любое_имя():`; с настройками `@event.player_join(position=3)` |
| функция | `def name(...):` - без декоратора; `@function("имя-не-идентификатор", hidden=True, description=[...], icon=item(...))` для настроек |
| процесс | `@process` / `@process("имя", ...)` |
| позиция строки | идёт по порядку; `position=N` только при пропуске строк |

Параметры функции: `x: text`, `n: number = 1`, `out: var` (ссылка на переменную), `items: plural[item]`,
`mode: enum = param(elements=[enum_element("a"), ...])`. Типы: `text number location vector item block sound
particle potion array map any var`. Тонкие настройки (слоты, описание, настоящее имя вроде `return`) - `param(...)`.

### Переменные

| Область | Как писать |
|:--|:--|
| line (строчная) | `x` - любое имя-идентификатор без объявления; `line["имя %player%"]` |
| local | объявить `x: local` в начале файла (или функции) - дальше просто `x`; или `local["x"]` |
| game | `x: game` / `game["%player%_kills"]` |
| save | `x: save` / `save["x"]` |

**Плейсхолдеры** работают и в текстах, и в именах переменных. Удобнее писать их f-строками - компилятор сам
соберёт `%var(...)`, `%math(...)`, `%length(...)`, `%val(...)` (нужен Python 3.15+):
`f"Убийств: {game['%player%_kills']}"`, `game[f"{placeholder.player}_kills"]`, `x = a + b * 2` (→ `%math(a+b*2)`),
`f"Бонус: {floor(bonus / 3)}, онлайн: {value.player_count()}"`.
В `%math(...)` переменная с обычным именем пишется просто именем и ищется по порядку line → local → game → save;
нестандартное имя идёт вложенным плейсхолдером (компилятор делает это сам). Строкой тоже можно:
`"Убийств: %var(%player%_kills)"`, `num("%math(a+b*2)")` - закрывающий `%` у функций-плейсхолдеров не нужен,
сервер оставит его как текст.

### Значения

| Значение | Python |
|:--|:--|
| число | `5`, `-1.5`, `a * 2 + 1`, `floor(x / 3)`, `len(l)`; строкой `num("%math(...)")` |
| текст | `"..."` - разбор по умолчанию plain (`config(text="legacy")` меняет его для файла); `text("...", "legacy" / "minimessage" / "json")` |
| перечисление | `enums.merging.SPACES` или `"SPACES"`; из переменной `enum("NORTH", facing)` |
| игровое значение | `value.location()`, `value.uuid(select="victim_entity")` |
| список / словарь | `[1, 2]`, `{"a": 1}`; с именем `array([...], name="...")`, `map({...}, name="...")` |
| пустой слот | `None` |
| предмет | `item("diamond_sword", count=3, name=..., lore=[...], enchantments={"sharpness": 5}, components={...})`, `item("air")`, сырой `item(b64="H4sI...")`, старая запись `item(snbt='{Count:1b,id:"minecraft:stone"}')` |
| прочее | `location(x, y, z, yaw, pitch)`, `vector(x, y, z)`, `block("minecraft:stone")`, `sound("id", volume=, pitch=, variation=, source=)`, `potion("id", amplifier=, duration=)`, `particle("TYPE", count=, first_spread=, second_spread=, x_motion=..., material=, color=, size=, to_color=, burst_impulse=)`, `cell("имя", global_=, storage=, storage_path=)`, `localized_text({"translations": {...}})`, `raw({...})` |

**Предметы.** `name`, `lore` - текстовые компоненты (строка или словарь), `enchantments`, `custom_data`,
`item_model`, `max_stack_size`, `damage`, `max_damage` - по имени, остальные компоненты - в `components={...}`
(префикс `minecraft:` можно не писать, `"!damage"` - удалить компонент). Типы NBT: `True`/`False` - byte 0/1,
`byte(n)`, `short(n)`, `long(n)`, `float32(x)`, `byte_array([...])`, `int_array([...])`, `long_array([...])`;
обычные `int` и `float` - int и double. Версия данных предмета по умолчанию 4903 (`data_version=` для другой).

### Действия

- Первый аргумент - позиционно (если он множественный - все его элементы: `variable.add(a, b, c)`), остальные по имени.
- Цель: `select="all_players"`.
- Результат пишется в переменную: `x = variable.add(a, b)`, `cx, _, cz = variable.get_all_coordinates(loc)`
  (`_` - не сохранять, хвостовые можно не писать), `[a, b] = ...` - массив переменных.
- Сахар: `x = v` (set_value), `x += n` / `x -= n`, `a, b = 1, 2` (set_multiple).
- `return`, `break`, `continue` - return_function, stop_repeat, skip_iteration.
- Функции: `f(x=1)`; по имени-значению `call("имя %var(x)", x=1)`. Процессы: `start(p(x=1), target_mode=..., local_variables_mode=...)`.
- Выборка по условию: `select.entity_by_conditional(entity.has_custom_tag(tag="t"))`.

### Условия и циклы

- `if` / `elif` / `else`; условие - вызов условия (`player.is_sneaking()`), сравнение `== != < <= > >=`,
  `a <= x <= b`, `x in [1, 2]`, `x in список`, `"k" in словарь.keys()`, просто значение (`if x:` → `x != 0`)
  и их сочетания через `and` / `or` / `not` (раскладываются во вложенные `if` и флаг-переменную).
- `elif` и `else:` + вложенный `if` - разные конструкции в JustMC и различаются при сборке.
- `while True:`, `while условие:`; циклы `for _ in range(n)`, `for i in range(a, b, шаг)`, `for v in список`,
  `for i, v in enumerate(список)`, `for k, v in словарь.items()` (и `.keys()` / `.values()`),
  остальные - `for i in repeat.<цикл>(...)`.
- `with controller.catch_exception() as err:` и другие блоки-контейнеры.

### Функции, списки, цели

- `return значение` в `@function`; такую функцию можно звать как значение: `s = plus(2, 3)`,
  `f"{plus(1, 2) * 2}"`. Результат лежит в локальной `__jmcpy_r_<имя>`. Аргументы - по позиции или по имени.
- `l[0]`, `l[0] = 5`, `l[0] += 1`, `m["k"]`, `m["k"] = v`, `a, b = l[0, 1]`, `a, b = m["a", "b"]`, `a, b = l`;
  `x *= 2`, `x /= 3`, `x %= 4`; `x = "да" if ok else "нет"`.
- `MAX = 5` вверху файла - постоянная: подставляется при сборке, `if DEBUG:` сворачивается.
- Цели: `select=target.all_players` (подсказки IDE), `value.current_health(select=target.victim_player)`;
  блок `with target.killer_player:` ставит цель всем действиям игрока и сущности внутри
  (декоратор в Python бывает только у `def`, поэтому для блока - `with`).

### Типы переменных

Тип можно объявить, и сборка проверит его. На сервере у переменной типа нет, поэтому это только проверка:

```python
hp: game[number]              # вверху файла: игровая переменная-число
names: save[list]

@event.player_join
def join():
    coins: number = 10        # строчная переменная-число
    title: text = "Новичок"
    coins = "много"           # ошибка: coins: нужен number, а значение - text
    title += 1                # ошибка: составное присваивание - только для чисел
    player.teleport(title)    # ошибка: location: нужен location, а title - text

def price(name: text) -> number:
    return prices[name]       # name - text, поэтому это ключ словаря, а не номер в списке
```

Типы: `number`, `text`, `location`, `vector`, `item`, `block`, `sound`, `particle`, `potion`, `array`, `map`, `any`;
можно и `int`, `float`, `str`, `list`, `dict`. Проверяется:
- присваивание объявленной переменной, когда тип значения известен (литерал, f-строка, `item(...)`,
  формула, другая объявленная переменная, функция с `-> тип`); результат действия не проверяется;
- `+= -= *= /= %=` - только для чисел;
- объявленная переменная в формуле, во входе действия (число, место, предмет, ...) и в аргументе функции;
- `return` в функции с `-> тип`.

Тип параметра функции (`n: number`) проверяется при вызове. В теле параметр можно переписать значением другого
типа (так бывает в рабочих мирах); строгий тип в теле - через `x: number`.

## Действия от переменной

Действие `variable.*`, у которого первый вход - значение, можно вызвать от самой переменной:

```python
l.append_value(5, 6)        # variable.append_value(l, values=[5, 6])
names.sort_any_list()       # names = variable.sort_any_list(names)
n = l.get_list_length()     # n = variable.get_list_length(l)
```

Без `=` результат пишется обратно в ту же переменную. Декомпилятор пишет такую форму сам.
(`.items()`, `.keys()`, `.values()` - это циклы по словарю, не действия.)

## Классы

Объект - словарь полей, метод - функция `Класс.метод`, `self` передаётся ссылкой (параметр-переменная),
так что метод меняет сам объект.

```python
class Fighter:
    hp = 20                       # поля со значениями по умолчанию
    damage = 3
    name = "?"
    def __init__(self, name):     # Fighter("Игрок"): словарь полей + вызов Fighter.__init__
        self.name = name
    def hit(self, other: Fighter):
        other.hp -= self.damage   # p.x - это p["x"]
        return 1 if other.hp <= 0 else 0
class Boss(Fighter):              # наследование: поля и методы родителя
    hp = 100
```

Тип переменной компилятор знает из `p = Fighter(...)`, `p: Fighter`, параметра `def f(p: Fighter)`,
`x: game[Fighter]` вверху файла или `def f() -> Fighter`. Методы выбираются при сборке (без виртуальных вызовов),
`@staticmethod` - без `self`. Поля объекта-параметра внутри функции берутся действием, а не плейсхолдером:
плейсхолдер по ссылке нашёл бы переменную, только если у вызывающего строчная переменная с тем же именем.

### Вызов функций

Сервер находит функцию по полному набору аргументов, поэтому компилятор сам передаёт пропущенные необязательные
пустыми (сервер подставит значение по умолчанию) и проверяет обязательные.
Строчные переменные функции свои: переменные вызвавшей строки в ней не видны (передавайте аргументами),
local - общие для события и всех вызванных функций.

### Оптимизатор

`compile -O` и `python -m jmcpy optimize world.json`: убирает код после `return` (и после `break`/`continue` в цикле),
пустые `if` без `else` и пустые `else` в конце, `x = x`; склеивает `x += 1; x += 2` (`x += 0` оставляет:
сервер при этом приводит значение к числу);
считает формулы из целых чисел (`%math(2*3+1)` → 7). Пустые циклы не трогает.

### Исходник в мире

`python -m jmcpy compile` кладёт сами файлы проекта (с комментариями) сжатыми в `custom_data` строк, у которых
своего `custom_data` нет; не хватает строк - добавляет скрытые пустые функции `__jmcpy_src.N` (не больше четверти
проекта). Декомпиляция возвращает исходник как был, если он в точности даёт строки мира; если код в мире правили -
переводит заново. `--no-source` - не класть.

### Вычисления при сборке

Обычный Python, который выполняется при сборке, а в мир попадает только результат:

```python
import math
from jmcpy import *

@compile_time
def ring(radius, count):
    step = 2 * math.pi / count
    return [location(round(radius * math.cos(i * step), 2), 64, round(radius * math.sin(i * step), 2))
            for i in range(count)]

SPAWNS = ring(20, 8)                                    # постоянная, посчитанная Python
PRICES = {k: v * 3 for k, v in {"sword": 10, "bow": 12}.items()}

@event.player_join
def join():
    player.teleport(SPAWNS[0])        # элемент постоянного списка подставляется при сборке
    points = ring(5, 4)               # вызов с постоянными аргументами - тоже при сборке
    player.send_message(f"{len(SPAWNS)}")
```

- Результат - то, что можно записать в мир: число, текст, список, словарь, `location(...)`, `item(...)`, `sound(...)`
  и другие значения jmcpy (`True`/`False` - 1/0). Иначе ошибка сборки.
- Аргументы вызова в обработчике - только постоянные (не переменные кода). `len(...)`, `sum(...)` и другие
  встроенные функции от результата тоже считаются при сборке; `f(*kit(1))` раскладывает список в аргументы.
- Функция с `@compile_time` в мир не попадает и видна только в своём файле.
- `sqrt`, `floor`, `sin` и другие функции формул jmcpy при сборке не считаются (это формулы сервера):
  внутри `@compile_time` берите `math.sqrt` и т.п. `byte(5)`, `float32(...)`, `int_array([...])` внутри
  `item(...)` сохраняют свой тип NBT.

**Безопасность.** Это выполнение кода из файла, поэтому по умолчанию выключено:
- сборка: `python -m jmcpy compile файл.py --compile-time` или `compile_project(..., compile_time=True)` (`from jmcpy.compiler import compile_project`);
  без флага `@compile_time` - ошибка сборки;
- `JMCPY_COMPILE_TIME=0` (или `false`/`no`/`off`) в окружении запрещает выполнение даже с флагом (для серверов, которые собирают чужой код);
- декомпиляция ничего не выполняет: исходник с `@compile_time`, сохранённый в мире, проверяется (то есть собирается)
  только с `decompile --trust-source`, иначе код восстанавливается из строк мира.

### Обновление данных

Действия, события, значения и описания лежат снимком в `jmcpy/data/`, подсказки IDE - в `jmcpy/api.py`.
Сами при запуске они не обновляются (сборка не зависит от интернета и одинакова в любой день):

```
python -m jmcpy update --check     # есть ли новое (код выхода 1 - есть), ничего не меняет
python -m jmcpy update             # скачать, показать добавленные/удалённые действия, перегенерировать api.py
python -m jmcpy update --assets ../justmc-assets --loc ../justmc-localization   # из локальных копий
```

`update` пишет в папку пакета, поэтому работает в копии исходников (`git clone` + `pip install -e .`);
установленный через pip пакет обновляют через pip.

Источники - открытые репозитории [justmc-assets](https://github.com/realDosed/justmc-assets) (GitHub) и
[justmc-localization](https://gitlab.com/justmc/justmc-localization) (GitLab).

### Сырая форма

`action("id", select=..., _inverted=True, _conditional="if_...", аргумент=значение)` - любая операция как есть,
`with action(...):` - с вложенными операциями; `@event("id")`, `value("id", select=...)`, перечисление строкой,
`item(b64=...)`, `raw({...})`, аргумент, которого нет в данных: `player.teleport(loc, **{"ignore_passengers": ...})`
(обычный `ignore_passengers=` тоже соберётся, но с предупреждением - вдруг опечатка). Декомпилятор пишет их только для того, чего нет в данных justmc-assets или что не
выражается иначе, так что код из более нового сервера всё равно собирается обратно.

## Что значит "по смыслу"

`jmcpy/normalize.py` приводит JSON к виду, в котором сравниваются два кода. Не различаются: число строкой или
числом, пустые хвостовые слоты массивов, пустые аргументы, значения по умолчанию звука/зелья/местоположения,
вложенный JSON в строках, тип разбора текста в имени функции/процесса (сервер берёт `rawText`), выборка у игровых
значений без выборки (`selector: null`), пустые `description`/`icon`/`is_hidden: FALSE` у функций, байты сжатия
предметов (сравнивается NBT). Всё остальное сохраняется точно, включая позиции строк, `custom_data`, слоты параметров.

## Устройство

| Файл | Что делает |
|:--|:--|
| `jmcpy/decompiler.py` | JSON → исходник |
| `jmcpy/compiler.py` | исходник (`ast`) → JSON |
| `jmcpy/normalize.py` | сравнение по смыслу |
| `jmcpy/nbt.py` | NBT предметов: чтение/запись, `item(...)` |
| `jmcpy/meta.py` | данные действий/событий/значений, имена и группы в Python |
| `jmcpy/dsl.py` | значения, области переменных, декораторы |
| `jmcpy/api.py` | **генерируется** `jmcpy/gen_api.py`: действия, события, значения, перечисления с описаниями |
| `jmcpy/data/` | из justmc-assets и justmc-localization; обновить: `python -m jmcpy update` |
| `jmcpy/update.py` | скачивание и сравнение данных, перегенерация `api.py` |
| `jmcpy/comptime.py` | `@compile_time`: выполнение Python при сборке (выключено по умолчанию) |

Тесты: `python tests/test_roundtrip.py` (выгрузки миров из `json_examples/` - её нет в репозитории, тогда тест
пропускается; свои папки - `JMCPY_WORLDS=путь1;путь2`),
`python tests/test_syntax.py`, `python tests/test_examples.py` (или pytest).

Старые выгрузки читаются так же, как их читает сервер: текст без `parsing` - legacy, `is_inverted` строкой
`"true"`/`"false"`, `conditional` строкой, позиция `0.0`, предметы в SNBT.

## Лицензия

MIT, см. [LICENSE](LICENSE).
