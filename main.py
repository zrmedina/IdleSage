from rich.console import Console

from idlesage.loader import SaveLoader
from idlesage.save import SaveData
from idlesage.parser.character import CharacterParser

console = Console()


def main():

    raw = SaveLoader("data.json").load()

    save = SaveData(raw)

    parser = CharacterParser(save)

    characters = parser.parse_all()

    console.rule("[bold cyan]IdleSage Characters")

    for character in characters:

        console.print()

        console.print(
            f"[bold]{character.class_name}[/bold]"
        )

        console.print(
            f"Combat Level : {character.combat_level}"
        )

        console.print(
            f"AFK Target   : {character.afk_target}"
        )

        console.print(
            f"Cards        : {len(character.cards)} equipped"
        )


if __name__ == "__main__":
    main()