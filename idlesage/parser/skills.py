from idlesage.models import Skill
from idlesage.skill_names import SKILL_NAMES


class SkillParser:

    @staticmethod
    def parse(levels, exp, exp_req):

        if not levels:
            return []

        if len(exp) != len(levels):
            raise ValueError(
                f"Exp0 length ({len(exp)}) does not match Lv0 ({len(levels)})"
            )

        if len(exp_req) != len(levels):
            raise ValueError(
                f"ExpReq0 length ({len(exp_req)}) does not match Lv0 ({len(levels)})"
            )

        skills = []

        for index, level in enumerate(levels):

            if index < len(SKILL_NAMES):
                name = SKILL_NAMES[index]
            else:
                name = f"Unknown{index}"

            skills.append(
                Skill(
                    index=index,
                    name=name,
                    level=level,
                    exp=exp[index],
                    exp_required=exp_req[index],
                )
            )

        return skills