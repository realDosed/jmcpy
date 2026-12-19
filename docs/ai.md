# Краткая страница для ИИ

[Документация](README.md) · [Язык](guide.md) · **Для ИИ** · [Действия](actions/README.md) · [События](events.md) · [Игровые значения](values.md)

Всё, что нужно, чтобы писать игры на jmcpy. Подробности - в [руководстве](guide.md), читать его целиком не нужно.
Код - обычный синтаксис Python, но выполняется он на сервере JustMC: библиотек Python нет.

```python
from jmcpy import *

config(text="minimessage")                 # разбор строк: "minimessage", "legacy" (&a) или "plain"

ROUND_TIME: const = 60                     # постоянная, подставляется при сборке
SPAWN: const = location(0.5, 64, 0.5)
SWORD: const = item("diamond_sword", name="<gold>Меч", lore=["<gray>Урон: 8"])

coins: save["%player%_coins"]              # у каждого игрока своё, хранится всегда
kills: game["%player%_kills"]              # у каждого игрока своё, до перезапуска мира
running = 0                                # общая переменная мира (game)
points = []                                # общий список
score = {}                                 # общий словарь: score["%player%"]


@event.world_start
def on_start():
    global points
    points = [location(0, 64, 0), location(10, 64, 0)]


@event.player_join
def on_join():
    global running
    kills = 0
    score["%player%"] = 0
    player.give_items(SWORD)
    player.send_message(f"<green>Привет, %player%! Монет: {coins}")
    if running == 0:
        running = 1
        timer(ROUND_TIME)                  # процесс идёт параллельно


@event.player_chat
def on_chat():
    if player.chat_message_equals("!монеты"):
        world.cancel_event()
        player.send_message(f"Монет: {coins}")


@event.player_kill_player
def on_kill():                             # цель по умолчанию и %player% - убийца
    reward(25)
    player.send_message("<red>Вы погибли", select=target.victim_player)


def reward(amount: number = 10):           # функция: вызов ждёт её конца
    global coins, kills
    coins += amount
    kills += 1


@process
def timer(left):
    global running
    while left > 0:
        player.send_action_bar(f"Осталось {left} с", select=target.all_players)
        code.wait(20)                      # тики: 20 = 1 секунда
        left -= 1
    running = 0
    for name, n in score.items():
        player.send_message(f"{name}: {n}", select=target.all_players)
```

## Правила

- **Снаружи** только импорт, `config`, постоянные, объявления переменных и `def`. Без декоратора - функция,
  `@process` - процесс, `@event.имя` - событие. Одно событие на проект описывайте один раз.
- **Переменные.** Имя внутри `def` живёт одно срабатывание. Общие объявляются вверху: `x = 0`, `x: game`, `x: save`.
  Функция, которая присваивает общую переменную (`x = 1`), начинается с `global x`.
  В других файлах проекта они доступны после `from main import *`.
  Данные игрока - `game["%player%_имя"]` или словарь по нику. Переменная без значения равна 0.
- **`%player%`** работает в событиях игрока и в функциях, вызванных из них. В процессе без игрока берите ник из
  параметра или цикла.
- **Цель** - `select=target.all_players`; для нескольких действий - `with target.all_players:`. Переменные `with` не
  затрагивает: чтобы сбросить данные всем, держите их в словаре и пишите `m = {}`, а код для каждого игрока запускайте
  процессом: `call(p(), target_mode="FOR_EACH_IN_SELECTION", select=target.all_players)`.
- **Условия:** `== != < <= > >=`, `and or not`, `x in [1, 2]`, `0 < x <= 5`, действия-условия `player.is_sneaking()`.
- **Циклы:** `for i in range(5)`, `for v in l`, `for i, v in enumerate(l)`, `for k, v in m.items()`, `while`,
  `break`, `continue`. В бесконечном цикле нужен `code.wait(...)`.
- **Формулы** прямо в коде: `+ - * / // %`, `floor`, `ceil`, `sqrt`, `sin`, `cos` (градусы), `min`, `max`, `len(l)`.
- **Текст** - только f-строки: `f"Счёт: {a + 1}"`. Склеить строки через `+` нельзя. Форматов вида `{x:02}` нет.
- **Списки и словари** как в Python: `l[0]`, `l.append(5)`, `l.remove(5)`, `m["k"] += 1`, `m.get(k, 0)`, `k in m`,
  `del m[k]`, `m.keys()`, `isinstance(x, map)`, `s.startswith("a")`, `", ".join(l)`.
- **Результат действия** - присваиванием: `p = variable.shift_all_coordinates(loc, 0, 1, 0)`.
- **Варианты** - строками: `player.set_gamemode("SPECTATOR")`. Лишний слот или результат - `_`.
- **Числа внутри** `sound`, `item`, `potion`, `particle` только готовые; в `location` и `vector` можно переменные.

## Часто нужное

```python
loc = value.location()                                  # игровые значения - со скобками
hp = value.current_health()
p = location(value.x_coordinate() + 5, 64, 0)
player.teleport(p)
player.send_title("<gold>Заголовок", "<gray>Подзаголовок", 5, 40, 10)
player.play_sound(sound("minecraft:entity.player.levelup", volume=1, pitch=1))
player.clear_inventory()
player.give_items(item("arrow", count=16), item("bow"))
player.set_gamemode("ADVENTURE")
if player.is_holding(item("emerald")):
    player.show_inventory_menu(_, _, item("stone"), name="Меню", custom_id="shop")
if value.open_inventory_custom_id() == "shop" and value.event_slot() == 2:
    world.cancel_event()
if variable.locations_distance(loc, p) < 2:
    entity.remove(select=target.all_mobs)
world.spawn_mob(item("zombie_spawn_egg"), location=p, health=20)
n = value.player_count()
```

## Поиск и сборка

```bash
jmcpy find сообщение                      # действия, события и значения с аргументами
jmcpy compile main.py -o world.json       # все ошибки сразу, с номерами строк
```

Не угадывайте имена: одного `jmcpy find` обычно достаточно, полный справочник читать не нужно. Чтобы узнать
варианты одного действия, ищите его по имени.
