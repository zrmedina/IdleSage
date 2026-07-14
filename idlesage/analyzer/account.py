from idlesage.models import Account
from idlesage.parser.character import CharacterParser


class AccountParser:

    def __init__(self, save):

        self.save = save

    def parse(self):

        account = Account()

        account.raw = self.save.raw

        account.characters = CharacterParser(self.save).parse_all()

        return account