from rich.console import Console
from rich.table import Table

console = Console()


class AccountReport:

    def print(self, account):

        console.rule("[bold green]IdleSage Account Summary")

        table = Table(show_header=False)

        table.add_row(
            "Characters",
            str(len(account.characters)),
        )

        table.add_row(
            "Average Level",
            str(account.average_level),
        )

        highest = account.highest_character

        if highest:

            table.add_row(
                "Highest Character",
                f"{highest.class_name} ({highest.combat_level})",
            )

        table.add_row(
            "Elite Classes",
            str(account.elite_count),
        )

        console.print(table)