"""Большой пример: выживание с волнами мобов. Нужен как живой тест сборки и разбора всего сразу."""
from jmcpy import *

WAVE_SIZE: const = 5
MAX_WAVES: const = 10
ARENA: const = location(0.5, 64, 0.5)
REWARDS: const = ["iron_sword", "bow", "golden_apple"]   # список: подставляется как значение

wave: game
alive: game
scores: game          # словарь "игрок -> очки"
top: game[Fighter]


class Fighter:
    name = ""
    hp = 20
    score = 0
    streak = 0

    def __init__(self, name):
        self.name = name

    def add_kill(self, bonus=0):
        self.score += 10 + bonus
        self.streak += 1
        if self.streak % 5 == 0:
            return 1
        return 0

    def reset_streak(self):
        self.streak = 0


@event.world_start
def on_start():
    wave = 0
    alive = 0
    scores = {}
    top = Fighter("никто")
    wave_loop()


@process
def wave_loop():
    while wave < MAX_WAVES:
        code.wait(200)
        wave += 1
        spawn_wave(wave)
        player.send_title(f"Волна {wave}", f"Мобов: {wave * WAVE_SIZE}", select=target.all_players)
    player.send_message("Победа!", select=target.all_players)


def spawn_wave(n: number):
    for i in range(n * WAVE_SIZE):
        angle = i * 360 / (n * WAVE_SIZE)
        world.spawn_mob(item("zombie_spawn_egg"), location=ARENA)
        alive += 1
    if n >= 5 and n % 5 == 0:
        world.spawn_mob(item("wither_skeleton_spawn_egg"), location=ARENA)
        alive += 1


@event.player_join
def on_join():
    me = Fighter("%player%")
    save["%player%_fighter"] = me
    scores["%player%"] = 0
    player.teleport(ARENA)
    player.send_message(f"Добро пожаловать, {me.name}! Волна {wave} из {MAX_WAVES}")
    for k, reward in enumerate(REWARDS):
        if k < wave:
            player.give_items(item("iron_sword"))


@event.entity_death
def on_mob_death():
    alive -= 1
    with target.killer_player:
        me: Fighter
        me = save["%player%_fighter"]
        bonus = 5 if wave > 3 else 0
        if me.add_kill(bonus):
            player.send_message(f"Серия {me.streak}!")
            player.give_items(item("golden_apple"))
        save["%player%_fighter"] = me
        scores["%player%"] = me.score
        if me.score > top.score:
            top = me
            player.send_message(f"Новый лидер: {top.name} ({top.score})", select=target.all_players)
    if alive <= 0 and wave > 0:
        player.send_message("Волна зачищена", select=target.all_players)


@event.player_death
def on_player_death():
    me: Fighter
    me = save["%player%_fighter"]
    me.reset_streak()
    save["%player%_fighter"] = me
    player.teleport(ARENA)


@event.player_chat
def on_chat():
    """Длинная строка: разрежется на скрытые функции on_chat.N."""
    total = 0
    for name, sc in scores.items():
        total += sc
    player.send_message(f"Всего очков: {total}")
    best_name, best = "", -1
    for name, sc in scores.items():
        if sc > best:
            best_name, best = name, sc
    player.send_message(f"Лучший: {best_name} - {best}")
    player.send_message("1")
    player.send_message("2")
    player.send_message("3")
    player.send_message("4")
    player.send_message("5")
    player.send_message("6")
    player.send_message("7")
    player.send_message("8")
    player.send_message("9")
    player.send_message("10")
    player.send_message("11")
    player.send_message("12")
    player.send_message("13")
    player.send_message("14")
    player.send_message("15")
    player.send_message("16")
    player.send_message("17")
    player.send_message("18")
    player.send_message("19")
    player.send_message("20")
    player.send_message("21")
    player.send_message("22")
    player.send_message("23")
    player.send_message("24")
    player.send_message("25")
    player.send_message("26")
    player.send_message("27")
    player.send_message("28")
    player.send_message("29")
    player.send_message("30")
    player.send_message("31")
    player.send_message("32")
    player.send_message("33")
    player.send_message("34")
    player.send_message("35")
    player.send_message("36")
    player.send_message("37")
    player.send_message("38")
    player.send_message("39")
    player.send_message("40")
    player.send_message("41")
    player.send_message("42")
    player.send_message("43")
    player.send_message("44")
    player.send_message("45")
    player.send_message("46")
    player.send_message("47")
    player.send_message("48")
    player.send_message("49")
    player.send_message("50")
    player.send_message("51")
    player.send_message("52")
    player.send_message("53")
    player.send_message("54")
    player.send_message("55")
    player.send_message("56")
    player.send_message("57")
    player.send_message("58")
    player.send_message("59")
    player.send_message("60")
    player.send_message(f"Итого: {total}, лучший {best_name}")
