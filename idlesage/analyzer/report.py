from rich.console import Console
from rich.table import Table

console = Console()


class Report:

    @staticmethod
    def print(result):

        console.rule("[bold cyan]IdleSage Audit")

        console.print()

        console.print(f"[green]Overall Score:[/green] {result.score}/100")

        console.print()

        table = Table(title="Recommendations")

        table.add_column("Priority")
        table.add_column("Category")
        table.add_column("Recommendation")

        for item in sorted(
            result.findings,
            key=lambda x: x.priority,
            reverse=True,
        ):

            table.add_row(
                str(item.priority),
                item.category,
                item.title,
            )

        console.print(table)