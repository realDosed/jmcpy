from jmcpy import *

START_COINS: const = 10                  # постоянная: подставляется при сборке
DEBUG: const = False                     # if DEBUG: сворачивается при сборке

coins: save                       # сохранённая переменная

@event.player.join                # категория событий игрока; короче: @event.player_join
def on_join():
    msg = "Привет, %player%!"     # строчная переменная, текст plain
    player.communication.send_message(msg)       # группа "общение"; короче: player.send_message
    player.movement.teleport(location(0.5, 64, 0.5))
    hp = value.statistic.current_health()        # категория значений; короче: value.current_health()
    if coins < START_COINS:
        coins += START_COINS
        player.give_items(item("diamond_sword", name="&bМеч героя", lore=["&7Первая строка", "&6Вторая"],
                               enchantments={"sharpness": 5}))
    elif coins >= 1000 and value.player_count() > 1:          # and / or раскладываются во вложенные if
        player.send_message("Богач!", merging=enums.merging.SPACES, select=target.all_players)
    else:
        player.send_message(text("&aС возвращением", "legacy"))
    player.send_message(f"Монет: {coins}, убийств: {game['%player%_kills']}")   # подстановки %var
    bonus = coins * 2 + 1                                                     # формула -> %math
    player.send_message(f"Бонус: {floor(bonus / 3)}, онлайн: {value.player_count()}")
    give_kit(3)                                    # аргументы по позиции
    player.send_message(f"Удвоено: {double(bonus)}")  # функция со значением прямо в тексте
    call(ticker(msg="Готовься"), local_variables_mode="COPY")
    if DEBUG:
        player.send_message("отладка")

@event.player.death
def on_death():
    with target.killer_player:                     # цель для всех действий игрока внутри
        player.send_message("Ты победил!")
        player.give_items(item("golden_apple"))
    game['%player%_kills'] += 1

def give_kit(amount: number = 1):
    for _ in range(amount):                        # repeat_multi_times
        player.give_items(item("apple", count=5))

def double(x: number):
    return x * 2                                   # результат - в локальной __jmcpy_r_double

@process
def ticker(msg: text):
    while player.is_sneaking():
        player.send_action_bar(msg)
        code.wait(1)
