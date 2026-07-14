from rich.console import Console
from rich.table import Table

console = Console()


class Explorer:

    def __init__(self, save):
        self.save = save

    def summary(self):

        table = Table(title="IdleSage Save Summary")

        table.add_column("Key")
        table.add_column("Type")

        for key in sorted(self.save.keys()):
            table.add_row(
                key,
                type(self.save[key]).__name__,
            )

        console.print(table)