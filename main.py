from rich.console import Console

from idlesage.loader import SaveLoader
from idlesage.save import SaveData
from idlesage.parser.account import AccountParser

from idlesage.audit.audit import Audit
from idlesage.reports.account import AccountReport

console = Console()


def print_character(character):

    console.rule(f"[bold cyan]{character.class_name}")

    console.print(f"Combat Level : {character.combat_level}")
    console.print(f"AFK Target   : {character.afk_target}")
    console.print(f"Cards        : {len(character.cards)} equipped")

    if character.equipment:

        console.print()
        console.print("[bold]Equipment[/bold]")

        console.print(f"Helmet : {character.equipment.helmet}")
        console.print(f"Weapon : {character.equipment.weapon}")
        console.print(f"Chest  : {character.equipment.chest}")
        console.print(f"Pants  : {character.equipment.pants}")
        console.print(f"Shoes  : {character.equipment.shoes}")
        console.print(f"Tool   : {character.equipment.tool}")
        console.print(f"Food   : {character.equipment.food}")

    console.print()


def main():

    raw = SaveLoader("data.json").load()

    save = SaveData(raw)

    account = AccountParser(save).parse()

    console.rule("[bold green]IdleSage[/bold green]")

    report = AccountReport()

    report.print(account)

    console.print()

    for character in account.characters:

        console.rule(
            f"[cyan]{character.class_name}"
        )

        console.print(
            f"Combat Level : {character.combat_level}"
        )

        console.print(
            f"AFK Target   : {character.afk_target}"
        )

    audit = Audit()

    findings = audit.run(account)

    console.rule("[bold yellow]Account Audit")

    for finding in findings:

        console.print(
            f"[{finding.severity}] {finding.title}"
        )

        console.print(
            f"  {finding.description}"
        )

        console.print()


if __name__ == "__main__":
    main()