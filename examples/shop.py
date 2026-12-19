"""Магазин: списки и словари, циклы, функции со значением, цели, тернарный оператор и типы переменных."""
from jmcpy import *

PRICE_SWORD: const = 50
PRICE_BOW: const = 35

prices: game[map]     # словарь "товар -> цена" (тип проверяется при сборке)
stock: game[list]     # список товаров
money: save[map]


@event.world_start
def setup():
    prices = {"sword": PRICE_SWORD, "bow": PRICE_BOW, "apple": 2}
    stock = ["sword", "bow", "apple"]
    for i, name in enumerate(stock):                    # repeat_for_each_in_list с индексом
        game[f"stock_{name}"] = 10 + i
    for name, price in prices.items():                  # repeat_for_each_map_entry
        game[f"sale_{name}"] = price * 0.9


def price_of(name: text) -> number:
    if name in prices.keys():                           # if_variable_map_has_key
        return prices[name]
    return -1


def can_buy(name: text):
    p = price_of(name)
    return 1 if p >= 0 and money["%player%"] >= p else 0


@event.player_right_click
def buy():
    want: text = "sword" if player.is_sneaking() else "apple"
    if can_buy(want):
        cost: number = price_of(want)
        money["%player%"] -= cost
        game[f"stock_{want}"] -= 1
        prize = item("diamond_sword") if want == "sword" else item("apple", count=8)
        player.give_items(prize)
        player.send_message(f"Куплено: {want} за {cost}, осталось {money['%player%']}")
    else:
        player.send_message("Не хватает монет", select=target.default_player)

    totals = [0, 0, 0]
    for k in range(3):                                  # repeat_on_range 0..2
        totals[k] = game[f"stock_{stock[k]}"]
    a, b, c = totals                                    # разложение списка
    player.send_message(f"На складе: {a} / {b} / {c}")
    first, second = stock[0, 1]                         # несколько элементов сразу
    sword, bow = prices["sword", "bow"]
    player.send_message(f"{first}={sword}, {second}={bow}")
    if want not in ["sword", "bow", "apple"]:
        player.send_message("Нет такого товара")
    if 1 <= len(stock) <= 5:
        player.send_message("Ассортимент маленький")


@event.player_join
def bonus():
    money["%player%"] *= 2
    money["%player%"] %= 1000
    for _ in range(3):
        money["%player%"] += 1
