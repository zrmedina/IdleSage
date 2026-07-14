from pathlib import Path
import json


class SaveLoader:

    def __init__(self, filename: str):
        self.filename = Path(filename)

    def load(self):

        if not self.filename.exists():
            raise FileNotFoundError(self.filename)

        with self.filename.open("r", encoding="utf8") as f:
            return json.load(f)