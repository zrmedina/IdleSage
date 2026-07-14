from idlesage.models import Character
from idlesage.parser.skills import SkillParser
from idlesage.parser.equipment import EquipmentParser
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
        # Class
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
        # Levels
        # -----------------------------
        levels = self.view.character_array("Lv0", index)
        exp = self.view.character_array("Exp0", index)
        exp_req = self.view.character_array("ExpReq0", index)

        if levels:
            character.combat_level = levels[0]

            skill_levels = levels[1:]
            skill_exp = exp
            skill_exp_req = exp_req[1:]

            if (
                len(skill_levels)
                == len(skill_exp)
                == len(skill_exp_req)
            ):
                character.skills = SkillParser.parse(
                    skill_levels,
                    skill_exp,
                    skill_exp_req,
                )

        # -----------------------------
        # Cards
        # -----------------------------
        cards = self.view.character_array(
            "CardEquip",
            index,
        )

        character.cards = Decoder.cards(cards)

        # -----------------------------
        # Equipment
        # -----------------------------
        equipment = self.view.character_value(
            "EquipOrder",
            index,
            None,
        )

        if equipment is not None:
            character.equipment = EquipmentParser.parse(
                equipment
            )

        return character

    def parse_all(self):

        return [
            self.parse(i)
            for i in range(8)
        ]