"""Классы как в JMCC: объект - словарь полей, метод - функция "Класс.метод", self передаётся ссылкой.

Поле `p.x` - это `p["x"]`, метод `p.move(1)` - вызов функции `Point.move` с self=p.
Тип переменной компилятор знает из `p = Point(...)`, `p: Point` или параметра `def f(p: Point)`.
"""
from jmcpy import *


class Point:
    x = 0
    y = 0

    def __init__(self, x, y=0):
        self.x = x
        self.y = y

    def move(self, dx, dy=0):
        self.x += dx
        self.y += dy

    def length(self):
        return sqrt(self.x ** 2 + self.y ** 2)


class Fighter:
    """Боец: здоровье, урон и счёт."""
    name = "?"
    hp = 20
    damage = 3
    kills = 0

    def __init__(self, name):
        self.name = name

    def hit(self, other: Fighter):
        other.hp -= self.damage
        if other.hp <= 0:
            self.kills += 1
            return 1
        return 0

    @staticmethod
    def default_hp():
        return 20


class Boss(Fighter):
    hp = 100
    damage = 8
    phase = 1


@event.player_join
def demo():
    p = Point(3, 4)
    p.move(1, -1)
    player.send_message(f"Точка ({p.x}, {p.y}), длина {p.length()}")

    hero = Fighter("%player%")
    boss = Boss("Дракон")
    while boss.hp > 0 and hero.hp > 0:
        if hero.hit(boss):
            player.send_message(f"{hero.name} победил {boss.name}!")
        boss.hit(hero)
        code.wait(10)
    game["%player%_hp"] = Fighter.default_hp()


@function
def heal(f: Fighter, amount: number = 5):
    f.hp = min(f.hp + amount, 20)
