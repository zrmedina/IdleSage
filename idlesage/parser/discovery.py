from dataclasses import dataclass
from collections import defaultdict
from typing import Any

from idlesage.save import SaveData


@dataclass
class SaveField:
    name: str
    kind: str
    count: int


class Discovery:

    def __init__(self, save: SaveData):
        self.save = save

    def discover(self):

        fields = []

        for name, value in sorted(self.save.groups.items()):

            if isinstance(value, dict):

                count = len(value)

                if count == 8:
                    kind = "character"

                elif count > 8:
                    kind = "indexed"

                else:
                    kind = "group"

            else:

                kind = "global"
                count = 1

            fields.append(
                SaveField(
                    name=name,
                    kind=kind,
                    count=count,
                )
            )

        return fields