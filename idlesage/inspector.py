from rich.console import Console
from rich.pretty import Pretty
from rich.table import Table

from idlesage.decoder import Decoder
from idlesage.decoders.class_decoder import ClassDecoder

console = Console()


class SaveInspector:

    def __init__(self, save):
        self.save = save

    def summary(self):

        console.rule("[bold cyan]Save Summary")

        console.print(f"Globals : {len(self.save.globals)}")
        console.print(f"Groups  : {len(self.save.groups)}")

        console.print()

        console.rule("[bold cyan]Character Groups")

        for group in self.save.groups_list():
            console.print(
                f"{group:<35} ({len(self.save.group(group))})"
            )

    def inspect_group(self, name):

        group = self.save.group(name)

        if not group:
            console.print(f"[red]Group '{name}' not found.[/red]")
            return

        console.rule(f"[bold green]{name}")

        table = Table(title="Group Summary")

        table.add_column("Character")
        table.add_column("Python Type")
        table.add_column("Length")

        for index in sorted(group.keys()):

            value = group[index]

            if isinstance(value, str):
                length = "-"
            else:
                try:
                    length = str(len(value))
                except TypeError:
                    length = "-"

            table.add_row(
                str(index),
                type(value).__name__,
                length,
            )

        console.print(table)
        console.print()

        for index in sorted(group.keys()):

            console.rule(f"Character {index}")

            value = group[index]

            # -----------------------------
            # Character Classes
            # -----------------------------
            if name == "CharacterClass":

                console.print(
                    f"{value} -> {ClassDecoder.decode(value)}"
                )

            # -----------------------------
            # Equipped Cards
            # -----------------------------
            elif name == "CardEquip":

                console.print(
                    Decoder.cards(value)
                )

            # -----------------------------
            # Everything Else
            # -----------------------------
            else:

                console.print(
                    Pretty(value, expand_all=True)
                )