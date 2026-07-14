from __future__ import annotations

import json
from pathlib import Path


class GameDatabase:
    def __init__(self, data_path: str | Path = "idlesage/data"):
        self.data_path = Path(data_path)

        self.classes = self._load("classes.json")
        self.cards = self._load("cards.json")
        self.items = self._load("items.json")
        self.maps = self._load("maps.json")
        self.talents = self._load("talents.json")
        self.bubbles = self._load("bubbles.json")
        self.skills = self._load("skills.json")

    def _load(self, filename: str) -> dict:
        path = self.data_path / filename

        if not path.exists():
            return {}

        with open(path, "r", encoding="utf8") as f:
            return json.load(f)

    def item_name(self, item_id: int) -> str:
        return self.items.get(str(item_id), f"Unknown Item ({item_id})")

    def card_name(self, card_id: int) -> str:
        return self.cards.get(str(card_id), f"Unknown Card ({card_id})")

    def talent_name(self, talent_id: int) -> str:
        return self.talents.get(str(talent_id), f"Unknown Talent ({talent_id})")

    def bubble_name(self, bubble_id: int) -> str:
        return self.bubbles.get(str(bubble_id), f"Unknown Bubble ({bubble_id})")

    def class_name(self, class_id: int) -> str:
        return self.classes.get(str(class_id), f"Unknown Class ({class_id})")

    def map_name(self, map_id: int) -> str:
        return self.maps.get(str(map_id), f"Unknown Map ({map_id})")