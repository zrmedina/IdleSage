from idlesage.models import Character
from idlesage.parser.skills import SkillParser
from idlesage.decoders.class_decoder import ClassDecoder
from idlesage.decoder import Decoder
from idlesage.save_view import SaveView


class CharacterParser:
    """
    Builds Character objects from the IdleOn save.
    """

    def __init__(self, save):
        self.view = SaveView(save)

    def parse(self, index: int) -> Character:

        character = Character(index=index)

        # -----------------------------
        # Character Class
        # -----------------------------
        class_id = self.view.character_value(
            "CharacterClass",
            index,
            -1,
        )

        character.class_id = class_id
        character.class_name = ClassDecoder.decode(class_id)

        # -----------------------------
        # AFK Target
        # -----------------------------
        character.afk_target = self.view.character_value(
            "AFKtarget",
            index,
            "",
        )

        # -----------------------------
        # Levels / Skills
        # -----------------------------
        levels = self.view.character_array(
            "Lv0",
            index,
        )

        exp = self.view.character_array(
            "Exp0",
            index,
        )

        exp_req = self.view.character_array(
            "ExpReq0",
            index,
        )

        if len(levels) > 0:
            character.combat_level = levels[0]

        if levels and exp and exp_req:
            character.skills = SkillParser.parse(
                levels,
                exp,
                exp_req,
            )

        # -----------------------------
        # Equipped Cards
        # -----------------------------
        cards = self.view.character_array(
            "CardEquip",
            index,
        )

        if cards:
            character.cards = Decoder.cards(cards)

        # -----------------------------
        # Equipment
        # -----------------------------
        equipment = self.view.character_value(
            "EquipOrder",
            index,
            {},
        )

        character.equipment = equipment

        return character

    def parse_all(self):

        characters = []

        for i in range(8):
            characters.append(self.parse(i))

        return characters