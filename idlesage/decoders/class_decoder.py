class ClassDecoder:
    MAP = {
        2: "Journeyman",
        8: "Barbarian",
        10: "Blood Berserker",
        12: "Divine Knight",
        22: "Siege Breaker",
        25: "Beast Master",
        34: "Elemental Sorcerer",
        36: "Bubonic Conjuror",
    }

    @classmethod
    def decode(cls, value: int) -> str:
        return cls.MAP.get(value, f"Unknown ({value})")