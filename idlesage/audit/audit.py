from idlesage.audit.finding import Finding
from idlesage.analyzers.character import CharacterAnalyzer


class Audit:

    def __init__(self):

        self.character_analyzer = CharacterAnalyzer()

    def run(self, account):

        findings = []

        for character in account.characters:

            character_findings = self.character_analyzer.analyze(character)

            for finding in character_findings:

                findings.append(

                    Finding(
                        severity="Medium",
                        title=character.class_name,
                        description=finding,
                    )

                )

        return findings