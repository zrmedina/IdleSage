from idlesage.models import Account
from idlesage.parser.character import CharacterParser


class AccountParser:
    """
    Builds a complete Account object from the save.
    """

    def __init__(self, save):
        self.save = save

    def parse(self) -> Account:

        account = Account()

        character_parser = CharacterParser(self.save)

        account.characters = character_parser.parse_all()

        return account