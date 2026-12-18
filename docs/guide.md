# Язык jmcpy

[Документация](README.md) · **Язык** · [Действия](actions/README.md) · [События](events.md) · [Игровые значения](values.md) · [Перечисления](enums.md) · [Плейсхолдеры](placeholders.md)

Как писать код JustMC Creative+ на Python: от событий до классов и вычислений при сборке. Установка и командная
строка - в [README](../README.md), все действия, события и значения - в справочнике по ссылкам выше.
Каждый пример на этой странице проверяет тест `tests/test_docs.py`: обычные собираются, а помеченные
`# не соберётся` дают ошибку сборки.

- [Основа](#основа)
- [События](#события)
- [Функции](#функции)
- [Процессы](#процессы)
- [Действия](#действия)
- [Цели](#цели)
- [Значения](#значения)
- [Предметы](#предметы)
- [Переменные](#переменные)
- [Типы переменных](#типы-переменных)
- [Постоянные](#постоянные)
- [Формулы и подстановки](#формулы-и-подстановки)
- [Списки и словари](#списки-и-словари)
- [Действия от переменной](#действия-от-переменной)
- [Условия](#условия)
- [Повторения](#повторения)
- [Классы](#классы)
- [Проект из нескольких файлов](#проект-из-нескольких-файлов)
- [Комментарии и исходник в мире](#комментарии-и-исходник-в-мире)
- [Длинные строки](#длинные-строки)
- [Вычисления при сборке](#вычисления-при-сборке)
- [Оптимизатор](#оптимизатор)
- [Сырая форма](#сырая-форма)
- [Декомпиляция](#декомпиляция)

## Основа

- Файл - обычный Python (`.py`, UTF-8). Первая строка - `from jmcpy import *`: так IDE и ИИ видят все действия,
  события и значения с описаниями по-русски.
- Код - внутри функций с `@event`, обычных `def` (функции JustMC) и `@process`. Вверху файла - объявления
  переменных (`coins: save`), постоянные (`MAX = 5`), классы и настройки файла (`config(...)`).
- Всё в snake_case: `player.send_message`, `@event.player_join`, `value.current_health()`.
- Каждый обработчик - отдельная строка кода в мире, в порядке файла.

```python
from jmcpy import *

@event.player_join
def on_join():
    player.send_message("Привет, %player%!")
```

Нужное ищется так же, как в меню `/dev`: по категориям. Набери `player.` - IDE покажет группы
(`player.communication`, `player.inventory`, ...), дальше - действия группы с описанием и аргументами.

| Что | Короче | По группам | Сырая форма |
|:--|:--|:--|:--|
| действие | `player.send_message(...)` | `player.communication.send_message(...)` | `action("player_send_message", ...)` |
| условие | `player.is_sneaking()` | `player.if_toggleable.is_sneaking()` | `action("if_player_is_sneaking")` |
| событие | `@event.player_join` | `@event.player.join` | `@event("player_join")` |
| значение | `value.location()` | `value.location_group.location()` | `value("location")` |
| вариант | `enums.merging.SPACES` | - | `"SPACES"` |

## События

```python
@event.player.join                # по категориям; короче: @event.player_join
def on_join():
    player.send_message("Привет!")

@event.player_death(position=5)   # настройки строки
def on_death():
    player.send_message("Ой")
```

- Имя функции-обработчика любое, его не видно в мире.
- `position=` нужен, только если строки в мире идут с пропусками: по умолчанию позиции идут по порядку.
- Отменяемое событие отменяет `world.cancel_event()`.
- Список событий с описаниями - [events.md](events.md).

## Функции

Любая `def` без декоратора - функция JustMC. Вызов - как в Python, аргументы по позиции или по имени.

```python
from jmcpy import *

@event.player_join
def on_join():
    give_kit(3)
    give_kit(amount=1)
    heal()

def give_kit(amount: number = 1):
    for _ in range(amount):
        player.give_items(item("apple", count=5))

def heal():
    player.set_health(20)
```

**Параметры.** Тип пишется аннотацией: `text number location vector item block sound particle potion array map any`.
Без значения по умолчанию параметр обязательный, с ним - необязательный (пропущенный придёт пустым, и сервер
подставит значение по умолчанию). Особые виды:

```python
from jmcpy import *

def add_to(out: var, n: number):                 # var - ссылка на переменную вызывающего
    out += n

def give_all(items: plural[item]):               # несколько значений
    player.give_items(items)

def pick(mode: enum = param(elements=[enum_element("fast"), enum_element("slow")], default_element="fast")):
    player.send_message(mode)

@event.player_join
def on_join():
    score = 0
    add_to(score, 5)                             # score станет 5
    give_all([item("stone"), item("dirt")])
    pick("slow")
```

**Значение функции.** `return значение` - и функцию можно звать как значение: в присваивании, условии, формуле,
f-строке. Результат лежит в локальной переменной `__jmcpy_r_<имя>`.

```python
from jmcpy import *

def double(x: number) -> number:
    return x * 2

@event.player_join
def on_join():
    a = double(5)
    if double(a) > 15:
        player.send_message(f"Удвоено: {double(a)}")
```

**Настройки функции** - декоратор `@function`: имя, которое не является идентификатором Python, скрытая функция,
описание, иконка, `custom_data`. Тонкая настройка параметра (слоты, описание, настоящее имя) - `param(...)`.

```python
from jmcpy import *

@function("выдать набор", hidden=True, description=["Выдаёт стартовый набор"], icon=item("chest"))
def kit(count: number = param(1, description="сколько наборов")):
    player.give_items(item("bread"), amount=count)

@event.player_join
def on_join():
    kit(2)                         # в мире вызов функции "выдать набор"
    call("выдать набор", count=1)  # по имени-значению (имя может быть и с плейсхолдерами)
```

Строчные переменные функции свои: переменные вызвавшей строки в ней не видны, их передают аргументами.
`local` - общие для события и всех вызванных из него функций.

Сервер находит функцию по полному набору аргументов, поэтому компилятор сам передаёт пропущенные
необязательные пустыми и проверяет, что обязательные переданы.

## Процессы

Процесс - функция, которая идёт параллельно. Объявляется `@process`, запускается `start(...)`.

```python
from jmcpy import *

@process
def ticker(msg: text):
    while player.is_sneaking():
        player.send_action_bar(msg)
        code.wait(1)

@event.player_join
def on_join():
    start(ticker(msg="Готовься"))
    start(ticker("Ещё раз"), target_mode="FOR_EACH_IN_SELECTION", local_variables_mode="COPY")
```

## Действия

```python
player.send_message("Привет")                          # первый аргумент - по позиции
player.send_message("а", "б", merging=enums.merging.SPACES)  # остальные - по имени
player.give_items(item("stone"), amount=3)
world.set_block(block("minecraft:stone"), location(0, 64, 0))
```

- Первый аргумент пишется по позиции. Если он принимает несколько значений, их перечисляют через запятую
  (`variable.add(a, b, c)`) или списком.
- Остальные аргументы - по имени. Список аргументов и вариантов у каждого действия - в [справочнике](actions/README.md).
- Пропущенный аргумент сервер берёт по умолчанию.

**Результат.** Действие `variable.*` пишет результат в переменную - это присваивание:

```python
total = variable.add(1, 2, 3)
x, y, z = variable.get_all_coordinates(value.location())
cx, _, cz = variable.get_all_coordinates(value.location())   # _ - не сохранять
```

Для частых действий есть обычный Python: `x = 5`, `x += 1`, `x = a + b * 2`, `a, b = 1, 2`, `len(l)`.

**Управление кодом:** `return`, `break`, `continue` - выход из функции, из цикла, к следующему шагу.
Остальное - `code.*`: `code.wait(20)`, `code.end_thread()`.

```python
for i in range(10):
    if i == 3:
        continue
    if i == 8:
        break
    code.wait(1)
```

**Контейнеры** - действия со своим блоком кода - пишутся через `with`:

```python
with controller.exception() as err:
    player.send_message("Внутри")
with controller.measure_time() as took:
    code.wait(5)
player.send_message(f"Заняло {took}")
```

## Цели

Кому действие - `select=`. Подсказки IDE - через `target.*`, строкой тоже можно.

```python
player.send_message("Всем", select=target.all_players)
player.send_message("Убийце", select="killer_player")
hp = value.current_health(select=target.victim_entity)
```

Блок `with target.<цель>:` ставит цель всем действиям игрока и сущности внутри:

```python
with target.killer_player:
    player.send_message("Ты победил!")
    player.give_items(item("golden_apple"))
```

Выборка: `select.*`, по условию - условие внутри:

```python
select.entity_by_conditional(entity.has_custom_tag(tag="boss"))
entity.set_current_health(1, select=target.current)
select.reset()
```

Все цели - в [справочнике действий](actions/README.md#цели).

## Значения

| Значение | Python |
|:--|:--|
| число | `5`, `-1.5`, формула `a * 2 + 1`, `floor(x / 3)`, `len(l)`; строкой `num("%math(a*2)")` |
| текст | `"..."` - разбор plain; `text("&aЦвет", "legacy")`, `"minimessage"`, `"json"`; для файла - `config(text="legacy")` |
| вариант | `enums.merging.SPACES` или `"SPACES"`; из переменной - `enum("NORTH", facing)` |
| игровое значение | `value.current_health()`, `value.location(select=target.victim_entity)` |
| местоположение | `location(x, y, z)`, `location(x, y, z, yaw, pitch)` |
| вектор | `vector(x, y, z)` |
| предмет | `item("diamond_sword", count=1, name=..., lore=[...], enchantments={...})` - ниже |
| блок | `block("minecraft:stone")`, `block("minecraft:oak_stairs[facing=north]")` |
| звук | `sound("minecraft:entity.experience_orb.pickup", volume=1, pitch=2, source="MASTER")` |
| частица | `particle("FLAME", count=5, first_spread=0.5, second_spread=0.5, x_motion=0.1, color=..., size=...)` |
| зелье | `potion("minecraft:speed", amplifier=1, duration=200)` |
| ячейка | `cell("имя", global_=True)` |
| список, словарь | `[1, 2]`, `{"a": 1}`; именованные - `array([...], name="...")`, `map({...}, name="...")` |
| пустой слот | `None` |
| прочее | `localized_text({"translations": {...}})`, `raw({...})` - любое значение как есть |

```python
loc = location(0.5, 64, 0.5, yaw=90)
player.play_sound(sound("minecraft:block.note_block.pling", pitch=2), location=loc)
player.display_particle(particle("FLAME", count=10, first_spread=0.3, second_spread=0.3), location=loc)
player.give_potion_effect(potion("minecraft:speed", amplifier=1, duration=200))
```

## Предметы

```python
sword = item("diamond_sword", name="&bМеч героя", lore=["&7Первая строка", "&6Вторая"],
             enchantments={"sharpness": 5, "unbreaking": 3})
apples = item("apple", count=16)
player.give_items(sword, apples)
```

- `name`, `lore` - текст (строка или текстовый компонент-словарь).
- По имени: `count`, `name`, `lore`, `enchantments`, `custom_data`, `item_model`, `max_stack_size`, `damage`,
  `max_damage`. Остальные компоненты - в `components={...}`, как в `/give`: префикс `minecraft:` можно не писать,
  `"!damage"` удаляет компонент.
- Типы NBT: `True`/`False` - байт 1/0, `byte(n)`, `short(n)`, `long(n)`, `float32(x)`, `byte_array([...])`,
  `int_array([...])`, `long_array([...])`; обычные `int` и `float` - int и double.
- Сырой предмет: `item(b64="H4sI...")`, старая запись - `item(snbt='{id:"minecraft:stone",Count:1b}')`.
- Версия данных предмета по умолчанию 4903, другая - `data_version=`.

```python
tool = item("netherite_pickaxe", components={"unbreakable": {}, "rarity": "epic", "max_stack_size": 1})
flag = item("stick", custom_data={"kit": "starter", "level": byte(2)})
player.give_items(tool, flag)
```

## Переменные

| Область | Как писать |
|:--|:--|
| line (строчная) | просто имя: `x = 5`; любое имя - `line["имя %player%"]` |
| local | объявить `x: local` - дальше просто `x`; или `local["x"]` |
| game | `x: game` / `game["%player%_kills"]` |
| save | `x: save` / `save["монеты %player%"]` |

```python
from jmcpy import *

coins: save                       # объявление вверху файла - для всего файла

@event.player_join
def on_join():
    hits: local                   # объявление внутри - для этой функции
    hits = 0
    coins += 10
    name = "Новичок"              # line без объявления
    save["%player%_visits"] += 1  # имя с плейсхолдером
    line["временное имя"] = 1
```

Переменная, созданная внутри `if`, `for` или `with`, видна и после блока, как в Python.
Имя, которое совпадает со словом Python или занято jmcpy (`line`, `value`, `player`, ...), пишут через
`line["..."]`, `game["..."]` и т.п.

## Типы переменных

Тип можно объявить - сборка его проверит. На сервере у переменной типа нет, поэтому это только проверка
при сборке.

```python
from jmcpy import *

hp: game[number]              # игровая переменная-число
names: save[list]

@event.player_join
def join():
    coins: number = 10        # строчная переменная-число
    title: text = "Новичок"
    hp = coins * 2
```

```python
# не соберётся: coins - число, а значение - текст
@event.player_join
def join():
    coins: number = 10
    coins = "много"
```

```python
# не соберётся: составное присваивание - только для чисел
@event.player_join
def join():
    title: text = "Новичок"
    title += 1
```

Типы: `number`, `text`, `location`, `vector`, `item`, `block`, `sound`, `particle`, `potion`, `array`, `map`,
`any`; можно `int`, `float`, `str`, `list`, `dict`. Проверяется присваивание объявленной переменной,
`+= -= *= /= %=`, объявленная переменная в формуле, во входе действия и в аргументе функции, `return` в функции
с `-> тип`. Тип параметра функции проверяется при вызове.

## Постоянные

Присваивание вверху файла - постоянная (принято писать имя в верхнем регистре): подставляется при сборке,
переменной в мире нет.
`if` от постоянной сворачивается.

```python
from jmcpy import *

START_COINS = 10
DEBUG = False
SPAWN = location(0.5, 64, 0.5)
KITS = ["меч", "лук"]

@event.player_join
def on_join():
    player.teleport(SPAWN)
    player.send_message(f"Набор: {KITS[0]}, монет: {START_COINS}")
    if DEBUG:
        player.send_message("отладка")    # в мир не попадёт
```

## Формулы и подстановки

Числа считает формула `%math(...)`, значения в тексте - плейсхолдеры. Компилятор собирает их сам из обычного
Python:

```python
a = 5
b = a * 2 + 1                                  # %math(a*2+1)
c = floor(b / 3) + abs(a - 10)                 # функции формул
player.send_message(f"a={a}, b={b}, корень={sqrt(b)}")
player.send_message(f"Убийств: {game['%player%_kills']}, онлайн: {value.player_count()}")
r = floor(placeholder.random * 10)             # %random% внутри формулы
```

- Функции формул: `abs sqrt cbrt root ceil floor sin cos sinr cosr asin acos atan2 sign round pow min max log ln
  clamp wrap`, постоянные `PI`, `E`.
- Операторы: `+ - * / // % **`, сравнения, `<< >>`, `& | ^`.
- Внутри `%math(...)` обычное имя переменной ищется по порядку line → local → game → save; нестандартное имя
  компилятор передаёт вложенным плейсхолдером.
- То же можно написать строкой: `"Убийств: %var(%player%_kills)"`, `num("%math(a+b*2)")`. Подробно - в
  [плейсхолдерах](placeholders.md).

## Списки и словари

```python
l = [1, 2, 3]
m = {"меч": 10, "лук": 12}
first = l[0]                    # номера с 0
l[0] = 5
l[1] += 1
price = m["меч"]
m["щит"] = 7
a, b = l[0, 1]                  # несколько элементов сразу
p1, p2 = m["меч", "лук"]
n = len(l)
if 5 in l and "меч" in m.keys():
    player.send_message(f"{n} {first} {price} {a} {b}")
```

## Действия от переменной

Действие `variable.*`, у которого первый вход - значение, можно вызвать от самой переменной.
Без `=` результат пишется обратно в ту же переменную.

```python
l = [3, 1, 2]
names = ["b", "a"]
l.append_value(5, 6)            # variable.append_value(l, 5, 6)
names.sort_any_list()           # names = variable.sort_any_list(names)
n = l.get_list_length()         # n = variable.get_list_length(l)
```

`.items()`, `.keys()`, `.values()` - это циклы по словарю, а не действия.

## Условия

```python
x = 5
if player.is_sneaking():                       # условие-действие
    player.send_message("Крадётся")
elif x > 3 and not player.is_flying():         # and / or / not
    player.send_message("Больше трёх")
else:
    player.send_message("Иначе")
if 0 < x <= 10:                                # цепочка сравнений
    player.send_message("в диапазоне")
if x in [1, 5, 7]:                             # одно из значений
    player.send_message("есть")
if x:                                          # x != 0
    player.send_message("не ноль")
ok = "да" if x > 2 else "нет"                  # условное значение
flag = player.is_sneaking() and x > 1          # условие как значение: 1 или 0
```

- Условие - вызов условия (`player.is_sneaking()`, `entity.is_mob()`, `variable.text_contains(...)`),
  сравнение `== != < <= > >=`, `in` / `not in` и их сочетания.
- `and` / `or` раскладываются во вложенные `if` и флаг-переменную, вызовы функций в условии считаются ровно
  тогда, когда это сделал бы Python.
- `elif` и `else:` с вложенным `if` - разные конструкции в JustMC, сборка их различает.

## Повторения

```python
for i in range(5):                        # 0..4
    player.send_message(f"{i}")
for i in range(1, 10, 2):
    code.wait(1)
for v in [1, 2, 3]:
    player.send_message(f"{v}")
l = ["a", "b"]
for i, v in enumerate(l):
    player.send_message(f"{i}: {v}")
m = {"a": 1}
for k, v in m.items():
    player.send_message(f"{k}={v}")
while player.is_sneaking():
    code.wait(1)
while True:
    code.wait(20)
    break
for loc in repeat.on_circle(value.location(), 3):   # остальные циклы - repeat.*
    player.display_particle(particle("FLAME"), location=loc)
```

`repeat.multi_times(n)` считает с 1: `for i in repeat.multi_times(3)` даёт 1, 2, 3.
`range` компилятор переводит сам.

## Классы

Объект - словарь полей, метод - функция `Класс.метод`, `self` передаётся ссылкой, поэтому метод меняет сам
объект.

```python
from jmcpy import *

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

    @staticmethod
    def roar():
        player.send_message("Р-р-р!", select=target.all_players)

@event.player_join
def on_join():
    me = Fighter("%player%")
    boss = Boss("Дракон")
    Boss.roar()
    if me.hit(boss):
        player.send_message(f"{boss.name} побеждён")
```

Тип переменной компилятор знает из `p = Fighter(...)`, `p: Fighter`, параметра `def f(p: Fighter)`,
объявления `x: game[Fighter]` или `def f() -> Fighter`. Метод выбирается при сборке.

## Проект из нескольких файлов

`python -m jmcpy compile папка -o world.json` собирает все `.py` папки как один код мира. Функции, процессы и
классы видны из всех файлов, объявления `x: game` и постоянные - в своём файле. Пример - `examples/arena/`.

```python
from jmcpy import *

config(custom_data="arena:config", text="legacy")   # настройки этого файла

@event.player_join
def on_join():
    player.send_message("&aПривет")                 # разбор legacy для всех строк файла
```

## Комментарии и исходник в мире

Комментарии Python в мир сами не попадают: у блоков кода нет места для текста. Поэтому `compile` кладёт
сами файлы проекта (с комментариями) сжатыми в `custom_data` строк. Если строк не хватает, добавляет скрытые
пустые функции `__jmcpy_src.N` (не больше четверти проекта). Декомпиляция возвращает исходник как был, если он
в точности даёт строки мира. Если код в мире потом правили, код переводится заново.
`--no-source` - не класть исходник.

## Длинные строки

У сервера есть предел длины строки кода (67 мест: блок - 1, блок с телом - 2 плюс тело). Компилятор сам
выносит куски длинной строки в скрытые функции: переменные, которые кусок меняет, передаются ссылкой, а
`return`, `break`, `continue` внутри куска работают как прежде. Писать ничего не нужно.

## Вычисления при сборке

Обычный Python, который выполняется при сборке; в мир попадает только результат. **По умолчанию выключено**:
это выполнение кода из файла. Включается `compile --compile-time`; `JMCPY_COMPILE_TIME=0` в окружении запрещает
его даже с флагом.

```python
import math
from jmcpy import *

@compile_time
def ring(radius, count):
    step = 2 * math.pi / count
    return [location(round(radius * math.cos(i * step), 2), 64, round(radius * math.sin(i * step), 2))
            for i in range(count)]

SPAWNS = ring(20, 8)

@event.player_join
def join():
    player.teleport(SPAWNS[0])
    player.send_message(f"{len(SPAWNS)} точек")
```

- Результат - то, что можно записать в мир: число, текст, список, словарь, `location(...)`, `item(...)` и другие
  значения jmcpy.
- Аргументы вызова в обработчике - только постоянные.
- `player`, `value` и всё, что выполняется на сервере, внутри `@compile_time` недоступно.
- Функции формул (`sqrt`, `floor`, ...) - это формулы сервера; при сборке берите `math.sqrt` и т.п.
- Функция с `@compile_time` в мир не попадает и видна только в своём файле. `len(...)`, `sum(...)` и другие
  встроенные функции от постоянной тоже считаются при сборке, `f(*kit(1))` раскладывает список в аргументы.
- Из Python: `compile_project(..., compile_time=True)` (`from jmcpy.compiler import compile_project`).
- Декомпиляция ничего не выполняет: исходник с `@compile_time`, сохранённый в мире, проверяется (то есть
  собирается) только с `decompile --trust-source`, иначе код восстанавливается из строк мира.

## Оптимизатор

`compile -O` или `python -m jmcpy optimize world.json`:

- убирает код после `return` (и после `break`/`continue` в цикле);
- убирает пустые `if` без `else`, пустые `else` в конце и `x = x`;
- склеивает `x += 1; x += 2`;
- считает формулы из целых чисел (`%math(2*3+1)` → 7).

`x += 0` и пустые циклы остаются: сервер при `x += 0` приводит значение к числу. Прибавления к имени с
плейсхолдером (`game["%random%"] += 1`) не склеиваются: каждое обращение - своя переменная.

## Сырая форма

Для того, чего нет в данных jmcpy (например, действие с более нового сервера), есть сырые формы - они
собираются как есть:

```python
action("player_send_message", messages=["Привет"], select="all_players")
with action("if_player_is_sneaking"):
    player.send_message("Крадётся")
x = value("current_health", select="default")
player.teleport(location(0, 64, 0), **{"new_argument": 1})   # аргумент, которого нет в данных
```

`@event("id")` - событие, `enum`-вариант строкой, `item(b64=...)`, `raw({...})` - любое значение.
Декомпилятор пишет сырую форму только там, где иначе нельзя, поэтому код всегда собирается обратно.

## Декомпиляция

`python -m jmcpy decompile world.json -o world.py` переводит мир в Python, `--split -o папка` раскладывает по
файлам, как в студии. Сборка обратно даёт тот же код по смыслу, а `.py` → JSON → `.py` - тот же текст.

- Обработчики, функции и процессы с именами-идентификаторами пишутся как есть. Другие имена получают
  Python-имя, а настоящее идёт в декоратор: `@function("выдать набор")`.
- Переменная с нестандартным именем пишется `line["..."]`, `game["..."]`.
- `python -m jmcpy roundtrip world.json` проверяет, что JSON → py → JSON сходится.
- Старые выгрузки читаются так же, как их читает сервер: текст без `parsing` - legacy, `is_inverted` строкой,
  `conditional` строкой, позиция `0.0`, предметы в SNBT.

"По смыслу" значит: не различаются число строкой или числом, пустые хвостовые слоты массивов, пустые аргументы,
значения по умолчанию звука, зелья и местоположения, вложенный JSON в строках, тип разбора текста в имени
функции, пустые описание и иконка функции, байты сжатия предметов (сравнивается NBT). Всё остальное
сохраняется точно, включая позиции строк, `custom_data` и слоты параметров.
