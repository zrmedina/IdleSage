from typing import Any

from idlesage.save import SaveData


class SaveView:
    """
    Safe wrapper around SaveData.

    Provides helper methods for reading grouped
    character data without repetitive indexing logic.
    """

    def __init__(self, save: SaveData):
        self.save = save

    def character_value(self, group: str, index: int, default=None):

        values = self.save.group(group)

        if not values:
            return default

        return values.get(index, default)

    def character_array(self, group: str, index: int):

        value = self.character_value(group, index)

        if value is None:
            return []

        return value

    def has_group(self, group: str):

        return bool(self.save.group(group))

    def groups(self):

        return self.save.groups_list()