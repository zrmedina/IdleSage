from __future__ import annotations

from dataclasses import dataclass, field


# ==========================================================
# Skills
# ==========================================================

@dataclass
class Skill:
    index: int
    name: str
    level: int
    exp: float = 0
    exp_required: float = 0


# ==========================================================
# Equipment
# ==========================================================

@dataclass
class EquipmentLoadout:
    helmet: str = ""
    weapon: str = ""
    chest: str = ""
    pendant: str = ""
    pants: str = ""
    shoes: str = ""

    tool: str = ""
    trap: str = ""
    skull: str = ""
    dna: str = ""

    food: list[str] = field(default_factory=list)


# ==========================================================
# Character
# ==========================================================

@dataclass
class Character:

    index: int

    class_id: int = -1
    class_name: str = "Unknown"

    combat_level: int = 0

    afk_target: str = ""

    skills: list[Skill] = field(default_factory=list)

    cards: list[str] = field(default_factory=list)

    equipment: EquipmentLoadout | None = None

    raw: dict = field(default_factory=dict)

    def get_skill(self, name: str):

        for skill in self.skills:

            if skill.name.lower() == name.lower():
                return skill

        return None


# ==========================================================
# Account
# ==========================================================

@dataclass
class Account:

    characters: list[Character] = field(default_factory=list)

    @property
    def highest_character(self):

        if not self.characters:
            return None

        return max(
            self.characters,
            key=lambda c: c.combat_level,
        )

    @property
    def average_level(self):

        if not self.characters:
            return 0

        return round(
            sum(c.combat_level for c in self.characters)
            / len(self.characters),
            1,
        )

    @property
    def elite_count(self):

        return sum(
            1
            for c in self.characters
            if c.class_id >= 20
        )