"""Арена из нескольких файлов: python -m jmcpy compile examples/arena

Функции, процессы и классы видны из всех файлов папки; объявления `x: game` - в своём файле.
"""
from jmcpy import *

config(custom_data="arena:config")   # custom_data всех строк этого файла

round_no: game


@function
def reset_round():
    round_no += 1
    game["alive"] = value.player_count()
    player.send_title(f"Раунд {round_no}", select=target.all_players)
