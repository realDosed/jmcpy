# Руководство по языку

[Документация](README.md) · **Язык** · [Действия](actions/README.md) · [События](events.md) · [Игровые значения](values.md) · [Перечисления](enums.md) · [Плейсхолдеры](placeholders.md)

Руководство описывает, как писать код JustMC Creative+ на Python с помощью jmcpy. Установка и командная строка
описаны в [README](../README.md), полный перечень действий, событий и значений приведён в справочнике.
Все примеры проверяются тестом `tests/test_docs.py`: обычные примеры должны собираться, а примеры с пометкой
`# не соберётся` - завершаться ошибкой сборки.

## Содержание

- [Основы](#основы)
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
- [Встраиваемые функции](#встраиваемые-функции)
- [Формулы и плейсхолдеры](#формулы-и-плейсхолдеры)
- [Списки и словари](#списки-и-словари)
- [Действия от переменной](#действия-от-переменной)
- [Условия](#условия)
- [Циклы](#циклы)
- [Классы](#классы)
- [Перечисления](#перечисления)
- [Проект из нескольких файлов](#проект-из-нескольких-файлов)
- [Исходник в мире](#исходник-в-мире)
- [Длинные строки](#длинные-строки)
- [Вычисления при сборке](#вычисления-при-сборке)
- [Оптимизация](#оптимизация)
- [Сырая форма](#сырая-форма)
- [Декомпиляция](#декомпиляция)
- [Настройка редактора](#настройка-редактора)

## Основы

Программа jmcpy - это файл Python в кодировке UTF-8. Он начинается со строки `from jmcpy import *`, которая
делает доступными все действия, события и значения, а также подсказки к ним в редакторе.

```python
from jmcpy import *

@event.player_join
def on_join():
    player.send_message("Привет, %player%!")
```

- Исполняемый код находится внутри обработчиков событий (`@event`), функций (`def`) и процессов (`@process`).
  Каждый из них становится отдельной строкой кода в мире, строки следуют в порядке файла.
- На верхнем уровне файла располагаются объявления переменных (`coins: save`), постоянные (`MAX: const = 5`),
  классы и настройки файла (`config(...)`).
- Все имена записываются в snake_case: `player.send_message`, `@event.player_join`, `value.current_health()`.

Действия, события и значения сгруппированы по категориям так же, как в меню `/dev`. Если ввести `player.`,
редактор покажет группы (`player.communication`, `player.inventory` и другие), а внутри группы - действия
с описаниями и аргументами. У каждого элемента есть несколько равнозначных форм записи:

| Элемент | Краткая форма | Форма с группой | Сырая форма |
|:--|:--|:--|:--|
| Действие | `player.send_message(...)` | `player.communication.send_message(...)` | `action("player_send_message", ...)` |
| Условие | `player.is_sneaking()` | `player.if_toggleable.is_sneaking()` | `action("if_player_is_sneaking")` |
| Событие | `@event.player_join` | `@event.player.join` | `@event("player_join")` |
| Игровое значение | `value.location()` | `value.location_group.location()` | `value("location")` |
| Вариант аргумента | `"SPACES"` | `enums.merging.SPACES` | `"SPACES"` |

## События

Обработчик события - функция с декоратором `@event`. Имя функции в мир не попадает и может быть любым.

```python
@event.player.join                # форма с категорией; краткая форма - @event.player_join
def on_join():
    player.send_message("Привет!")

@event.player_death(position=5)   # настройки строки
def on_death():
    player.send_message("Ой")
```

- Параметр `position` нужен, только если строки в мире расположены с пропусками. По умолчанию позиции
  назначаются по порядку.
- Отменяемое событие отменяется действием `world.cancel_event()`.
- Перечень событий приведён в [справочнике событий](events.md).

## Функции

Любая функция `def` без декоратора становится функцией JustMC. Вызов записывается как в Python, аргументы
передаются по позиции или по имени.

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

### Параметры

Тип параметра задаётся аннотацией: `text`, `number`, `location`, `vector`, `item`, `block`, `sound`,
`particle`, `potion`, `array`, `map`, `any`. Параметр без значения по умолчанию обязателен. Если необязательный
параметр не передан, функция получает пустое значение, и сервер подставляет значение по умолчанию.

```python
from jmcpy import *

def add_to(out: var, n: number):                 # var - ссылка на переменную вызывающего кода
    out += n

def give_all(items: plural[item]):               # несколько значений
    player.give_items(items)

def pick(mode: enum = param(elements=[enum_element("fast"), enum_element("slow")], default_element="fast")):
    player.send_message(mode)

@event.player_join
def on_join():
    score = 0
    add_to(score, 5)                             # после вызова score равна 5
    give_all([item("stone"), item("dirt")])
    pick("slow")
```

Сервер находит функцию по полному набору аргументов, поэтому компилятор сам передаёт пропущенные
необязательные аргументы пустыми и проверяет наличие обязательных.

### Возвращаемое значение

Функция с `return значение` может использоваться как значение: в присваивании, условии, формуле и f-строке.
Тип результата указывается после `->`. Сборка проверяет, что каждый `return` возвращает значение этого типа и
что результат используется в подходящем месте.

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

```python
# не соберётся: функция должна возвращать число
def name() -> number:
    return "Игрок"
```

Результат хранится в локальной переменной `__jmcpy_r_<имя функции>`.

### Настройки функции

Декоратор `@function` задаёт имя, которое не является идентификатором Python, скрытость, описание, иконку и
`custom_data`. Параметры настраиваются через `param(...)`: слоты, описание, настоящее имя.

```python
from jmcpy import *

@function("выдать набор", hidden=True, description=["Выдаёт стартовый набор"], icon=item("chest"))
def kit(count: number = param(1, description="сколько наборов")):
    player.give_items(item("bread"), amount=count)

@event.player_join
def on_join():
    kit(2)                         # вызов функции "выдать набор"
    call("выдать набор", count=1)  # вызов по имени; имя может содержать плейсхолдеры
```

### Область видимости

Строчные переменные функции принадлежат только ей: переменные вызывающей строки внутри функции не видны,
их нужно передавать аргументами. Локальные переменные (`local`) общие для события и всех функций, вызванных
из него.

## Процессы

Процесс - функция, которая выполняется параллельно с вызвавшим её кодом. Процесс объявляется декоратором
`@process` и запускается обычным вызовом. Настройки запуска задаются через `call(...)`.

```python
from jmcpy import *

@process
def ticker(msg: text):
    while player.is_sneaking():
        player.send_action_bar(msg)
        code.wait(1)

@event.player_join
def on_join():
    ticker(msg="Готовься")
    call(ticker("Ещё раз"), target_mode="FOR_EACH_IN_SELECTION", local_variables_mode="COPY")
    call(process("ticker", msg="По имени"))   # процесс по имени-значению
```

| Запись | Назначение |
|:--|:--|
| `f(a=1)`, `p(a=1)` | Вызов функции, запуск процесса с настройками по умолчанию |
| `call(p(a=1), target_mode=..., local_variables_mode=..., select=...)` | Запуск процесса с настройками |
| `call("имя", a=1)` | Вызов функции по имени-значению (имя может содержать плейсхолдеры) |
| `call(process("имя", a=1), ...)` | Запуск процесса по имени-значению |

## Действия

```python
player.send_message("Привет")                                 # первый аргумент - по позиции
player.send_message("а", "б", merging="SPACES")                 # остальные - по имени
player.give_items(item("stone"), amount=3)
world.set_block(block("minecraft:stone"), location(0, 64, 0))
```

- Первый аргумент передаётся по позиции. Если он принимает несколько значений, они перечисляются через
  запятую (`variable.add(a, b, c)`) или передаются списком.
- Остальные аргументы передаются по имени. Пропущенный аргумент получает значение по умолчанию.
- Вариант аргумента записывается строкой: `merging="SPACES"`. Внутри кавычек редактор предлагает только варианты
  этого аргумента. О неизвестном варианте компилятор предупреждает и подсказывает похожие.
- Аргументы и варианты каждого действия перечислены в [справочнике действий](actions/README.md).

### Результат действия

Действия `variable.*` записывают результат в переменную. Такой вызов записывается как присваивание:

```python
total = variable.add(1, 2, 3)
x, y, z = variable.get_all_coordinates(value.location())
cx, _, cz = variable.get_all_coordinates(value.location())   # _ - значение не сохраняется
```

Для распространённых операций достаточно обычного Python: `x = 5`, `x += 1`, `x = a + b * 2`, `a, b = 1, 2`,
`len(l)`.

### Управление выполнением

`return`, `break` и `continue` завершают функцию, прерывают цикл и переходят к следующему шагу цикла.
Остальные действия управления находятся в разделе `code`: `code.wait(20)`, `code.end_thread()`.

```python
for i in range(10):
    if i == 3:
        continue
    if i == 8:
        break
    code.wait(1)
```

### Действия с блоком кода

Действия, которые содержат собственный блок кода, записываются через `with`:

```python
with controller.exception() as err:
    player.send_message("Внутри")
with controller.measure_time() as took:
    code.wait(5)
player.send_message(f"Заняло {took}")
```

## Цели

Цель действия задаётся параметром `select`. Константы `target.*` дают подсказки в редакторе, строковая
запись также допустима.

```python
player.send_message("Всем", select=target.all_players)
player.send_message("Убийце", select="killer_player")
hp = value.current_health(select=target.victim_entity)
```

Блок `with target.<цель>:` задаёт цель для всех действий игрока и сущности внутри блока:

```python
with target.killer_player:
    player.send_message("Ты победил!")
    player.give_items(item("golden_apple"))
```

Выборка формируется действиями `select.*`. Для выборки по условию условие передаётся аргументом:

```python
select.entity_by_conditional(entity.has_custom_tag(tag="boss"))
entity.set_current_health(1, select=target.current)
select.reset()
```

Перечень целей приведён в [справочнике действий](actions/README.md#цели).

## Значения

| Значение | Запись |
|:--|:--|
| Число | `5`, `-1.5`, формула `a * 2 + 1`, `floor(x / 3)`, `len(l)`; строкой - `num("%math(a*2)")` |
| Текст | `"..."` (разбор plain); `text("&aЦвет", "legacy")`, также `"minimessage"` и `"json"`; для всего файла - `config(text="legacy")` |
| Вариант | `"SPACES"` или `enums.merging.SPACES`; из переменной - `enum("NORTH", facing)` |
| Игровое значение | `value.current_health()`, `value.location(select=target.victim_entity)` |
| Местоположение | `location(x, y, z)`, `location(x, y, z, yaw, pitch)` |
| Вектор | `vector(x, y, z)` |
| Предмет | `item("diamond_sword", count=1, name=..., lore=[...], enchantments={...})`, см. [Предметы](#предметы) |
| Блок | `block("minecraft:stone")`, `block("minecraft:oak_stairs[facing=north]")` |
| Звук | `sound("minecraft:entity.experience_orb.pickup", volume=1, pitch=2, source="MASTER")` |
| Частица | `particle("FLAME", count=5, first_spread=0.5, second_spread=0.5, x_motion=0.1, color=..., size=...)` |
| Зелье | `potion("minecraft:speed", amplifier=1, duration=200)` |
| Ячейка | `cell("имя", global_=True)` |
| Список, словарь | `[1, 2]`, `{"a": 1}`; с именем - `list([...], name="...")`, `map({...}, name="...")` |
| Пропуск, пустой слот | `_`, см. [Пропуск](#пропуск) |
| Прочее | `localized_text({"translations": {...}})`; любое значение как есть - `raw({...})` |

### Пропуск

Знак `_` заменяет пустое место в списке значений.

```python
from jmcpy import *

@event.player_join
def on_join():
    player.expand_inventory_menu(item("stone"), _, _, item("diamond"))   # два пустых слота
    marks = [_, "а", _, "б"]                                             # пропущенные элементы
    x, _, z = variable.get_all_coordinates(value.location())             # ненужный результат
```

- В аргументе-предмете `_` - пустой предмет, то же самое, что `item("air")`.
- В остальных списках `_` - пропущенный элемент, то же самое, что `None`.
- В аргументах своих функций и в обычных списках тип элементов неизвестен, поэтому пустой предмет записывается
  полностью: `item("air")`.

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

- `name` и `lore` принимают текст: строку или текстовый компонент в виде словаря.
- Именованные параметры: `count`, `name`, `lore`, `enchantments`, `custom_data`, `item_model`,
  `max_stack_size`, `damage`, `max_damage`.
- Остальные компоненты задаются в `components={...}` так же, как в команде `/give`. Префикс `minecraft:`
  можно опустить, запись `"!damage"` удаляет компонент.
- Типы NBT: `True` и `False` - байт 1 и 0; `byte(n)`, `short(n)`, `long(n)`, `float32(x)`, `byte_array([...])`,
  `int_array([...])`, `long_array([...])`. Обычные `int` и `float` записываются как int и double.
- Предмет в исходном виде: `item(b64="H4sI...")`; в устаревшей записи SNBT -
  `item(snbt='{id:"minecraft:stone",Count:1b}')`.
- Версия данных предмета по умолчанию - 4903, другая задаётся параметром `data_version`.

```python
tool = item("netherite_pickaxe", components={"unbreakable": {}, "rarity": "epic", "max_stack_size": 1})
flag = item("stick", custom_data={"kit": "starter", "level": byte(2)})
player.give_items(tool, flag)
```

## Переменные

У переменных JustMC четыре области видимости:

| Область | Запись |
|:--|:--|
| Строчная (`line`) | Имя без объявления: `x = 5` |
| Локальная (`local`) | `local.x`, или объявление `x: local` и далее `x` |
| Игровая (`game`) | `game.x`, или объявление `x: game` и далее `x` |
| Сохраняемая (`save`) | `save.x`, или объявление `x: save` и далее `x` |

Запись через точку (`local.item`) подходит для любого имени-идентификатора и не требует объявления. Она
удобна, когда имя совпадает со словом jmcpy (`item`, `vector`) или уже используется другой переменной.
Имя, которое не является идентификатором (с пробелами, плейсхолдерами или словом Python вроде `class`),
записывается в квадратных скобках: `game["%player%_kills"]`, `local["class"]`, `line["временное имя"]`.

```python
from jmcpy import *

coins: save                       # объявление на верхнем уровне действует во всём файле

@event.player_join
def on_join():
    hits: local                   # объявление внутри функции действует только в ней
    hits = 0
    coins += 10
    local.item = item("stone")    # запись через точку
    name = "Новичок"              # строчная переменная
    save["%player%_visits"] += 1  # имя с плейсхолдером
    line["временное имя"] = 1
```

Переменная, созданная внутри `if`, `for` или `with`, доступна и после блока, как в Python.

### Игровые переменные как в Python

Присваивание на верхнем уровне файла создаёт игровую переменную с начальным значением, а имена внутри функций
остаются строчными. Указывать области в таком случае не нужно.

```python
from jmcpy import *

kills = 0                         # игровая переменная
limit: number = 10                # игровая переменная с типом
names = []

@event.player_join
def on_join():
    global kills                  # функция изменяет переменную файла
    kills += 1
    left = limit - kills          # чтение не требует global, left - строчная
    names.append_value("%player%")
    player.send_message(f"Осталось: {left}")
```

- Начальные значения присваиваются при запуске мира, в начале первого обработчика `@event.world_start`. Если
  такого обработчика в проекте нет, компилятор добавляет его.
- Чтобы присвоить переменной новое значение, в функции нужна строка `global kills`. Без неё `kills = 5` создаёт
  отдельную строчную переменную (компилятор выводит предупреждение), а `kills += 1` - ошибка сборки.
- Запись `kills: game = 0` тоже задаёт начальное значение, но `global` для неё не обязателен.
- Для `save`, `local` и имён с плейсхолдерами начальное значение на верхнем уровне не задаётся.
- Декомпилятор записывает игровые переменные в виде `kills: game`.

Для переменных, объявленных вверху файла с областью (`kills: game`), строка `global kills` на сборку не влияет,
но без неё редактор показывает при наведении `Unbound`. Декомпилятор добавляет такую строку сам.
Локальные переменные он объявляет внутри функций.

### Объявление с другим именем

Имя Python может состоять только из букв, цифр и знака `_`. Для переменной с другими символами в имени
можно объявить короткое имя: в аннотации указывается область и настоящее имя.

```python
from jmcpy import *

kills: game[f"%player%_kills"]      # для всего файла
team: local
score: game[f"team{team}$score"]    # имя с подстановкой значения

@event.player_join
def on_join():
    tmp: line[f"временное имя"] = 1 # только для этой функции
    kills += 1
    score += kills
    player.send_message(f"Убийств: {kills}, счёт: {score}, {tmp}")
```

Имя в объявлении записывается f-строкой, даже если в нём нет вставок. Обычную строку в аннотации редактор
считает именем типа и сообщает о синтаксической ошибке. Сборка принимает обе записи.

При сборке короткое имя заменяется записью из объявления, поэтому подстановки в имени вычисляются в момент
обращения. Параметр функции или объявление `x: local` внутри функции перекрывает короткое имя файла.
Совпадение короткого имени с параметром той же функции считается ошибкой.

## Типы переменных

Для переменной можно объявить тип, и сборка будет его проверять. На сервере у переменных нет типов, поэтому
это проверка только на этапе сборки.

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
# не соберётся: составное присваивание допустимо только для чисел
@event.player_join
def join():
    title: text = "Новичок"
    title += 1
```

Доступные типы: `number`, `text`, `location`, `vector`, `item`, `block`, `sound`, `particle`, `potion`,
`array`, `map`, `any`, а также `int`, `float`, `str`, `list`, `dict`. Проверяются:

- присваивание объявленной переменной;
- операторы `+=`, `-=`, `*=`, `/=`, `%=`;
- объявленная переменная в формуле, в аргументе действия и в аргументе функции;
- `return` в функции с указанным типом результата;
- тип параметра функции при её вызове.

## Постоянные

Постоянная объявляется на верхнем уровне файла словом `const`. Её значение подставляется при сборке, переменная
в мире не создаётся. Имена постоянных принято записывать в верхнем регистре. Условие от постоянной
вычисляется при сборке.

```python
from jmcpy import *

START_COINS: const = 10
DEBUG: const = False
SPAWN: const = location(0.5, 64, 0.5)
KITS: const = ["меч", "лук"]

@event.player_join
def on_join():
    player.teleport(SPAWN)
    player.send_message(f"Набор: {KITS[0]}, монет: {START_COINS}")
    if DEBUG:
        player.send_message("отладка")    # в мир не попадает
```

- Слово `const` обязательно: присваивание `MAX = 5` без него создаёт игровую переменную.
- Тип указывается в скобках и проверяется при сборке: `MAX: const[number] = 5`.
- `Final` означает то же самое, что `const`. С импортом `from typing import Final` редактор показывает точный
  тип значения.
- Постоянная действует в своём файле. В другой файл она передаётся импортом: `from .config import MAX`.
- Изменить постоянную нельзя. Чтобы получить изменяемую копию, её присваивают переменной: `kits = KITS`.

## Встраиваемые функции

Тело функции с декоратором `@inline` подставляется на место вызова. Отдельная функция в мире не создаётся,
поэтому вызов не занимает блок, а результат можно использовать в условиях и формулах.

```python
from jmcpy import *

@inline
def is_alive():
    return value.current_health() > 0

@inline
def sword(level, amount=1):
    result = item("diamond_sword")
    result.set_item_name(text(f"&bМеч {level} уровня", "legacy"))
    result.set_item_amount(amount)
    result.add_item_enchantment("sharpness", level)
    result.set_item_component("food", "{nutrition:3,saturation:1.5f}")
    if level > 3:
        result.set_item_unbreakable()
    return result

BEST: const = sword(5)

@event.player_join
def on_join():
    if is_alive():
        player.give_items(sword(1, amount=2), BEST)    # готовые предметы, без действий над ними
    level = value.food_level()
    player.give_items(sword(level))                    # уровень известен только серверу: остаются действия
```

Всё, что известно при сборке, вычисляется сразу: числа, строки, списки, условия, поля объектов и предметы.
Для предмета при сборке выполняются название, описание, количество, чары, компоненты, метки, редкость,
свечение, неразрушимость, планирование и размер стопки. Прочие действия, а также действия с плейсхолдерами
и значениями, известными только серверу, остаются в коде мира.

- Параметры передаются по значению, а объекты классов и параметры с типом `var` - по ссылке.
- Локальные переменные получают имена вида `sword_result` и не пересекаются с переменными вокруг вызова.
- Рекурсия и `return` внутри цикла в `@inline` не поддерживаются.
- Функция доступна из всех файлов проекта. Декоратор применим и к методам класса.
- Функция, от которой не остаётся действий, может задавать значение постоянной или члена перечисления.
- При декомпиляции мира без сохранённого исходника функция не восстанавливается: в мире есть только
  подставленный код.

## Формулы и плейсхолдеры

Числа вычисляются формулой `%math(...)`, значения в тексте подставляются плейсхолдерами. Компилятор строит
их из обычных выражений Python:

```python
a = 5
b = a * 2 + 1                                  # %math(a*2+1)
c = floor(b / 3) + abs(a - 10)                 # функции формул
player.send_message(f"a={a}, b={b}, корень={sqrt(b)}")
player.send_message(f"Убийств: {game['%player%_kills']}, онлайн: {value.player_count()}")
r = floor(placeholder.random * 10)             # %random% внутри формулы
```

- Функции формул: `abs`, `sqrt`, `cbrt`, `root`, `ceil`, `floor`, `sin`, `cos`, `sinr`, `cosr`, `asin`, `acos`,
  `atan2`, `sign`, `round`, `pow`, `min`, `max`, `log`, `ln`, `clamp`, `wrap`. Постоянные: `PI`, `E`.
- Операторы: `+ - * / // % **`, сравнения, `<< >>`, `& | ^`.
- Внутри `%math(...)` имя переменной ищется в областях по порядку: line, local, game, save. Имя, которое
  нельзя записать в формуле напрямую, компилятор передаёт вложенным плейсхолдером.
- Плейсхолдеры можно записывать и строкой: `"Убийств: %var(%player%_kills)"`, `num("%math(a+b*2)")`.
  Подробнее - в разделе [Плейсхолдеры](placeholders.md).

## Списки и словари

```python
l = [1, 2, 3]
m = {"меч": 10, "лук": 12}
first = l[0]                    # нумерация с 0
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

`x = [...]` и `x = {...}` создают список и словарь, как в Python: переменные внутри заменяются своими значениями.

```python
team = []                       # то же, что variable.create_list()
stats = {}                      # то же, что variable.create_map()
coins = 5
row = [coins, coins * 2]        # 5 и 10
info = {"монеты": coins}
```

Фабрики `list([...])` и `map({...})` записывают готовое значение: содержимое не вычисляется, и переменная внутри
остаётся ссылкой. Они нужны редко - для списка с именем (`list([1, 2], name="Мой список")`) и при декомпиляции
миров, где значение записано именно так.

## Действия от переменной

Действие `variable.*`, первый аргумент которого - значение, можно вызвать от самой переменной. Если результат
не присваивается, он записывается обратно в ту же переменную.

```python
l = [3, 1, 2]
names = ["b", "a"]
l.append_value(5, 6)            # variable.append_value(l, 5, 6)
names.sort_any_list()           # names = variable.sort_any_list(names)
n = l.get_list_length()         # n = variable.get_list_length(l)
```

Методы `.items()`, `.keys()` и `.values()` используются для циклов по словарю и действиями не являются.

## Условия

```python
x = 5
if player.is_sneaking():                       # условие-действие
    player.send_message("Крадётся")
elif x > 3 and not player.is_flying():         # and, or, not
    player.send_message("Больше трёх")
else:
    player.send_message("Иначе")
if 0 < x <= 10:                                # цепочка сравнений
    player.send_message("В диапазоне")
if x in [1, 5, 7]:                             # одно из значений
    player.send_message("Есть")
if x:                                          # то же, что x != 0
    player.send_message("Не ноль")
ok = "да" if x > 2 else "нет"                  # условное выражение
flag = player.is_sneaking() and x > 1          # условие как значение: 1 или 0
```

- Условием может быть условие-действие (`player.is_sneaking()`, `entity.is_mob()`,
  `variable.text_contains(...)`), сравнение `== != < <= > >=`, проверка `in` или `not in`, а также их сочетания.
- Выражения с `and` и `or` раскладываются во вложенные условия. Функции внутри условия вызываются в тех же
  случаях, что и в Python.
- `elif` и `else` с вложенным `if` - разные конструкции JustMC, и сборка их различает.

## Циклы

```python
for i in range(5):                        # 0, 1, 2, 3, 4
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

Цикл `range` компилятор переводит сам. Цикл `repeat.multi_times(n)` считает с единицы:
`for i in repeat.multi_times(3)` даёт 1, 2, 3.

## Классы

Объект хранится как словарь полей, метод - как функция с именем `Класс.метод`. `self` передаётся по ссылке,
поэтому метод изменяет сам объект.

```python
from jmcpy import *

class Fighter:
    hp = 20                       # поля и их значения по умолчанию
    damage = 3
    name = "?"

    def __init__(self, name):     # Fighter("Игрок") создаёт словарь полей и вызывает Fighter.__init__
        self.name = name

    def hit(self, other: Fighter):
        other.hp -= self.damage   # p.x - то же, что p["x"]
        return 1 if other.hp <= 0 else 0

class Boss(Fighter):              # наследование полей и методов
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

Класс переменной компилятор определяет по присваиванию `p = Fighter(...)`, аннотации `p: Fighter`, параметру
`def f(p: Fighter)`, объявлению `x: game[Fighter]` или типу результата `def f() -> Fighter`. Метод выбирается
при сборке.

## Перечисления

Класс с базовым классом `Enum` задаёт набор именованных значений. Членом может быть число, текст, предмет,
любое другое значение или объект класса.

```python
from jmcpy import *

class Gun:
    def __init__(self, title, damage, ammo=10):
        self.title = title
        self.damage = damage
        self.ammo = ammo

    def shoot(self):
        player.send_message(f"{self.title}: урон {self.damage}")

    @inline
    def icon(self):
        result = item("stick")
        result.set_item_name(self.title)
        return result

class Guns(Enum):
    PISTOL = Gun("Пистолет", 5)
    RIFLE = Gun("Винтовка", 8, ammo=30)

class Team(Enum):
    RED = "red"
    BLUE = "blue"

@event.player_join
def on_join():
    Guns.PISTOL.shoot()
    damage = Guns.RIFLE.damage              # 8, вычислено при сборке
    player.give_items(Guns.PISTOL.icon())   # готовый предмет

    gun = Guns.RIFLE                        # своя копия, её поля можно менять
    gun.ammo -= 1

    for g in Guns:
        player.send_message(f"{g.title}: {g.damage}")
    if len(Guns) > 1 and Team.RED != Team.BLUE:
        player.send_message(Guns.PISTOL.name)     # имя члена: PISTOL
```

- Члены подставляются при сборке, переменные в мире не создаются. Перечисление доступно из всех файлов.
- Член выбирается по имени: `Guns.PISTOL`, `Guns["PISTOL"]` или `Guns[key]`, где `key` - переменная с именем.
- `auto()` присваивает номер по порядку, начиная с 1.
- Имя перечисления можно указать как тип: `def f(team: Team)`.
- Члены неизменяемы. Метод, который меняет поля, работает с копией, и компилятор выводит предупреждение.
- `name` и `value` возвращают имя и значение члена, если у класса объекта нет поля с таким именем.
- Методы описываются в классе значения, а не в самом перечислении.

## Проект из нескольких файлов

Команда `jmcpy compile папка -o world.json` собирает все файлы `.py` в папке и вложенных папках как один код
мира. Стартового файла нет: точки входа - обработчики событий, их запускает сервер. Порядок файлов значения
не имеет. Функции, процессы, классы и перечисления доступны из всех файлов без импорта. Объявления
переменных действуют только в своём файле, постоянные - в своём и в тех, куда они импортированы
(`from .config import MAX`). Остальные импорты между файлами (`from .shop import buy`) нужны только
редактору для подсказок; декомпилятор добавляет их сам. Пример проекта - `examples/arena/`.

```python
from jmcpy import *

config(custom_data="arena:config", text="legacy")   # настройки этого файла

@event.player_join
def on_join():
    player.send_message("&aПривет")                 # текст разбирается как legacy
```

## Исходник в мире

У блоков кода нет места для комментариев, поэтому `compile` сохраняет файлы проекта вместе с комментариями
в сжатом виде в `custom_data` строк. Если строк не хватает, добавляются скрытые пустые функции
`__jmcpy_src.N`, но не больше четверти от числа строк проекта. При декомпиляции сохранённый исходник
возвращается без изменений, если он в точности соответствует строкам мира. Если код в мире изменили, он
переводится заново. Параметр `--no-source` отключает сохранение исходника.

## Длинные строки

Длина строки кода на сервере ограничена 67 местами: блок занимает одно место, блок с вложенным кодом - два и
места вложенного кода. Компилятор автоматически выносит части длинной строки в скрытые функции. Переменные,
которые изменяет вынесенная часть, передаются по ссылке, а `return`, `break` и `continue` внутри неё работают
так же, как без разбиения.

## Вычисления при сборке

Функция с декоратором `@compile_time` выполняется как обычный Python во время сборки, в мир попадает только её
результат. Поскольку это выполнение кода из файла, возможность **по умолчанию отключена**. Она включается
параметром `compile --compile-time`. Переменная окружения `JMCPY_COMPILE_TIME=0` запрещает такие вычисления
даже при указанном параметре.

```python
import math
from jmcpy import *

@compile_time
def ring(radius, count):
    step = 2 * math.pi / count
    return [location(round(radius * math.cos(i * step), 2), 64, round(radius * math.sin(i * step), 2))
            for i in range(count)]

SPAWNS: const = ring(20, 8)

@event.player_join
def join():
    player.teleport(SPAWNS[0])
    player.send_message(f"{len(SPAWNS)} точек")
```

- Результат должен быть значением, которое можно записать в мир: число, текст, список, словарь,
  `location(...)`, `item(...)` и другие значения jmcpy.
- При вызове из обработчика допускаются только постоянные аргументы.
- `player`, `value` и всё, что выполняется на сервере, внутри `@compile_time` недоступно.
- Функции формул (`sqrt`, `floor` и другие) вычисляются сервером. Внутри `@compile_time` следует использовать
  `math.sqrt` и аналоги.
- Функция с `@compile_time` в мир не попадает и доступна только в своём файле. Встроенные функции
  (`len`, `sum` и другие) от постоянных также вычисляются при сборке, а `f(*kit(1))` раскладывает список
  в аргументы.
- Из Python сборка с вычислениями вызывается так: `compile_project(..., compile_time=True)`
  (`from jmcpy.compiler import compile_project`).
- Декомпиляция ничего не выполняет. Сохранённый в мире исходник с `@compile_time` проверяется только
  с параметром `decompile --trust-source`, иначе код восстанавливается из строк мира.

## Оптимизация

Оптимизация включается параметром `compile -O` или выполняется командой `jmcpy optimize world.json`.
Оптимизатор:

- удаляет код после `return`, а в цикле - после `break` и `continue`;
- удаляет пустые `if` без `else`, пустые завершающие `else` и присваивания `x = x`;
- объединяет последовательные `x += 1` и `x += 2`;
- вычисляет формулы из целых чисел (`%math(2*3+1)` становится 7).

`x += 0` и пустые циклы сохраняются: при `x += 0` сервер приводит значение к числу. Прибавления к переменной
с плейсхолдером в имени (`game["%random%"] += 1`) не объединяются, поскольку каждое обращение может указывать
на другую переменную.

## Сырая форма

Для элементов, которых нет в данных jmcpy (например, действий с более новой версии сервера), предусмотрена
сырая форма. Она собирается без изменений:

```python
action("player_send_message", messages=["Привет"], select="all_players")
with action("if_player_is_sneaking"):
    player.send_message("Крадётся")
x = value("current_health", select="default")
player.teleport(location(0, 64, 0), **{"new_argument": 1})   # аргумент, которого нет в данных
```

Также доступны `@event("id")` для событий, строковая запись вариантов, `item(b64=...)` для предметов и
`raw({...})` для любых значений. Декомпилятор использует сырую форму только там, где другая запись невозможна,
поэтому результат всегда собирается обратно.

## Декомпиляция

`jmcpy decompile world.json -o world.py` переводит код мира в Python. Собранный обратно код совпадает
с исходным по смыслу, а повторная декомпиляция даёт тот же текст.

С параметром `--split -o папка` код раскладывается по файлам. Уровень разделения задаётся значением
параметра:

| Значение | Раскладка |
|:--|:--|
| `handler` (по умолчанию) | Каждая строка кода в своём файле: `events/player_join.py`, `functions/<имя>.py`, `processes/<имя>.py` |
| `group` | Функции и процессы с общим префиксом имени (`shop$buy`, `shop$sell`) в одном файле `shop.py`, остальные - в `functions.py`, `processes.py` и `events.py` |

Если в мире сохранены пути файлов студии, используются они. Функции из других файлов импортируются
в начале файла.

- События, действия, условия и игровые значения записываются в форме с группой, как в меню:
  `@event.player.click_inventory`, `player.communication.send_message(...)`,
  `player.if_toggleable.is_sneaking()`, `value.statistic.current_health()`. Краткая форма собирается так же.
- Обработчики, функции и процессы с именами-идентификаторами сохраняют имена. Для остальных выбирается имя
  Python, а настоящее имя указывается в декораторе: `@function("выдать набор")`.
- Переменные, имя которых нельзя записать напрямую, записываются через точку (`local.item`) или в квадратных
  скобках (`game["%player%_kills"]`). Для имени в скобках, которое встречается в файле несколько раз,
  декомпилятор добавляет объявление с другим именем: `kills: game[f"%player%_kills"]`.
- У функции указывается тип результата (`-> number`), если все её `return` возвращают значения одного типа.
- `jmcpy roundtrip world.json` проверяет, что преобразование JSON → Python → JSON сохраняет код.
- Устаревшие выгрузки читаются так же, как их читает сервер: текст без `parsing` считается legacy,
  `is_inverted` и `conditional` могут быть строками, позиция - дробным числом, предметы - в записи SNBT.

Совпадение по смыслу означает, что не учитываются: число в виде строки или числа, пустые слоты в конце
массивов, пустые аргументы, значения по умолчанию у звука, зелья и местоположения, вложенный JSON в строках,
тип разбора текста в имени функции, пустые описание и иконка функции, способ сжатия предметов (сравнивается
содержимое NBT). Всё остальное сохраняется точно, включая позиции строк, `custom_data` и слоты параметров.

## Настройка редактора

Подойдёт любой редактор с поддержкой Python. Для VS Code рекомендуется расширение Python от Microsoft: оно
включает Pylance, который показывает подсказки и описания для `player.`, `@event.`, `value.` и других имён.

Pylance и Ruff проверяют код как обычный Python и отмечают ошибками конструкции, корректные для jmcpy:
объявления `x: game` ("Variable not allowed in type expression"), имена без присваивания ("is not defined"),
`param(...)` в параметрах, функции из других файлов проекта. Чтобы отключить эти проверки, в папку с кодом
добавляются настройки:

```bash
jmcpy init папка     # .vscode/settings.json
```

Настройки Pylance и Ruff записываются в `.vscode/settings.json`. Если файл уже есть, в него добавляются
только недостающие ключи, остальные настройки и комментарии сохраняются. `decompile --split` создаёт
настройки автоматически, если их нет ни в выходной папке, ни в папках выше.

VS Code читает `.vscode/settings.json` из корня открытой папки, поэтому открывать нужно папку с настройками
или создать их командой `jmcpy init` в той папке, которая открыта. Файл `pyrightconfig.json` в корне папки,
если он есть, Pylance предпочитает этим настройкам.

Если при наведении на `player`, `game` и другие имена jmcpy редактор показывает `Any` без описания, Pylance
не нашёл установленный пакет. Нужно выбрать в редакторе интерпретатор Python, в который установлен jmcpy
(команда "Python: Select Interpreter"). При установке из исходников используется
`pip install -e . --config-settings editable_mode=compat`, см. [README](../README.md#установка).
Подсказки и описания продолжают работать, при наведении на переменную показывается её область
(`coins: save`). Корректность кода проверяет `jmcpy compile`: сообщения об ошибках указывают файл и строку.
