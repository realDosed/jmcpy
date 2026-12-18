from jmcpy import *


class Stats:
    kills = 0
    deaths = 0

    def ratio(self):
        return self.kills / max(self.deaths, 1)


@event.player_join
def on_join():
    s = Stats()
    save["%player%_stats"] = s
    player.teleport(location(0.5, 65, 0.5))
    reset_round()                                     # функция из config.py


@event.player_death
def on_death():
    s: Stats
    s = save["%player%_stats"]
    s.deaths += 1
    save["%player%_stats"] = s
    game["alive"] -= 1
    if game["alive"] <= 1:
        start(finish())


@process
def finish():
    code.wait(60)
    reset_round()
