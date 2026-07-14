from dataclasses import dataclass
from typing import List


@dataclass
class EquipmentLoadout:

    helmet: str = ""

    weapon: str = ""

    chest: str = ""

    pendant: str = ""

    pants: str = ""

    ring1: str = ""

    shoes: str = ""

    ring2: str = ""

    tool: str = ""

    trap_box: str = ""

    skull: str = ""

    dna_gun: str = ""

    food: List[str] = None


class EquipmentParser:

    @staticmethod
    def parse(raw):

        loadout = EquipmentLoadout()

        gear = raw[0]

        tools = raw[1]

        food = raw[2]

        loadout.helmet = gear["0"]

        loadout.weapon = gear["1"]

        loadout.chest = gear["2"]

        loadout.pendant = gear["3"]

        loadout.pants = gear["4"]

        loadout.ring1 = gear["5"]

        loadout.shoes = gear["6"]

        loadout.ring2 = gear["7"]

        loadout.tool = tools["0"]

        loadout.trap_box = tools["4"]

        loadout.skull = tools["5"]

        loadout.dna_gun = tools["6"]

        loadout.food = []

        for i in range(16):

            item = food[str(i)]

            if item != "Blank":

                loadout.food.append(item)

        return loadout