"""Вычисления при сборке: @compile_time и постоянные, посчитанные обычным Python.

Собирать с флагом (выполнение Python при сборке по умолчанию выключено):
    python -m jmcpy compile examples/compile_time.py --compile-time
"""
import math

from jmcpy import *


@compile_time
def ring(radius, count, y=64):
    """Места по кругу - считаются при сборке, в мир попадают готовым списком."""
    step = 2 * math.pi / count
    return [location(round(radius * math.cos(i * step), 2), y, round(radius * math.sin(i * step), 2))
            for i in range(count)]


@compile_time
def kit(level):
    """Набор предметов по уровню."""
    swords = ["wooden_sword", "stone_sword", "iron_sword", "diamond_sword"]
    return [item(swords[min(level, 3)]), item("bread", count=4 + level * 4)]


SPAWNS: const = ring(20, 8)
PRICES: const = {name: base * 3 for name, base in {"sword": 10, "bow": 12, "arrow": 1}.items()}
LEVELS: const = [n * n * 100 for n in range(1, 6)]     # опыт для уровней: 100, 400, 900, ...


@event.player_join
def join():
    player.teleport(SPAWNS[0])                   # элемент известен при сборке - подставлен сам
    player.give_items(*kit(1))
    player.send_message(f"Точек появления: {len(SPAWNS)}, первая цена: {PRICES['sword']}")


@event.player_respawn
def respawn():
    spawns = SPAWNS                              # весь список - значением
    spot = spawns.get_list_random_value()
    player.teleport(spot)


def need_xp(level: number) -> number:
    levels = LEVELS
    return levels[level]
