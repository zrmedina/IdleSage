from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Skill:
    index: int
    name: str
    level: int
    exp: float = 0
    exp_required: float = 0


@dataclass
class Character:

    index: int

    class_id: int = -1
    class_name: str = "Unknown"

    combat_level: int = 0

    afk_target: str = ""

    skills: list[Skill] = field(default_factory=list)

    cards: list[str] = field(default_factory=list)

    equipment: dict = field(default_factory=dict)

    raw: dict = field(default_factory=dict)

    def get_skill(self, name: str):

        for skill in self.skills:

            if skill.name.lower() == name.lower():

                return skill

        return None


@dataclass
class Account:

    characters: list[Character] = field(default_factory=list)