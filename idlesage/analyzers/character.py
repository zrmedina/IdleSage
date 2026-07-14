class CharacterAnalyzer:
    """
    Analyzes a parsed Character object and returns
    a list of recommendations.
    """

    def analyze(self, character):

        findings = []

        #
        # Food
        #
        if character.equipment:

            if len(character.equipment.food) == 0:
                findings.append("No food equipped.")

        #
        # Cards
        #
        if len(character.cards) < 8:
            findings.append(
                f"Only {len(character.cards)} cards equipped."
            )

        #
        # Placeholder for future checks
        #

        return findings