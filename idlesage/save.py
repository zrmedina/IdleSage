from collections import defaultdict
from typing import Any


class SaveData:

    def __init__(self, raw: dict[str, Any]):

        self.raw = raw

        self.groups = defaultdict(dict)

        self.globals = {}

        self._index()

    def _index(self):

        """
        Automatically groups fields ending in _0 ... _7
        """

        for key, value in self.raw.items():

            if "_" in key:

                prefix, suffix = key.rsplit("_", 1)

                if suffix.isdigit():

                    self.groups[prefix][int(suffix)] = value

                    continue

            self.globals[key] = value

    def group(self, name):

        return self.groups.get(name, {})

    def global_value(self, name):

        return self.globals.get(name)

    def groups_list(self):

        return sorted(self.groups.keys())

    def globals_list(self):

        return sorted(self.globals.keys())