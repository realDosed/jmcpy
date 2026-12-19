"""Перечисления, встраиваемые функции и постоянные на примере оружия.

`Guns.PISTOL` - объект класса Gun, известный при сборке: его поля подставляются сразу.
`icon` - @inline: в мире остаётся готовый предмет, а не действия, которые его собирают.
"""
from jmcpy import *

RELOAD: const[number] = 40            # тиков на перезарядку
TAG: const = "gun"

ammo: game[f"%player%_ammo"]


class Gun:
    def __init__(self, title, material, damage, clip=10):
        self.title = title
        self.material = material
        self.damage = damage
        self.clip = clip

    def hit(self):
        entity.damage(self.damage, select=target.victim_entity)
        player.send_action_bar(f"{self.title}: {self.damage}")

    @inline
    def info(self) -> str:
        return f"{self.title}: урон {self.damage}, патронов {self.clip}"


class Guns(Enum):
    PISTOL = Gun("Пистолет", "iron_hoe", 5)
    RIFLE = Gun("Винтовка", "diamond_hoe", 8, clip=30)


@inline
def icon(title, material, level):
    result = item("iron_hoe")
    if material == "diamond_hoe":
        result = item("diamond_hoe")
    result.set_item_name(text(f"&e{title}", "legacy"))
    result.set_item_lore([text("&7Оружие", "legacy"), text(f"&7Урон {level}", "legacy")])
    result.add_item_enchantment("sharpness", level)
    result.set_item_custom_tag(TAG, title)
    result.set_item_unbreakable()
    return result


PISTOL: const = icon(Guns.PISTOL.title, Guns.PISTOL.material, Guns.PISTOL.damage)
RIFLE: const = icon(Guns.RIFLE.title, Guns.RIFLE.material, Guns.RIFLE.damage)


@event.player.join
def on_join():
    global ammo
    player.give_items(PISTOL, RIFLE)
    ammo = Guns.PISTOL.clip
    for gun in Guns:
        player.send_message(gun.info())


@event.player.damage_player
def on_damage():
    global ammo
    if ammo > 0:
        ammo -= 1
        Guns.PISTOL.hit()
    else:
        code.wait(RELOAD)
        ammo = Guns.PISTOL.clip
