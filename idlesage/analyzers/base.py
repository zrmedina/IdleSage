from dataclasses import dataclass, field


@dataclass
class Finding:
    title: str
    description: str
    priority: int = 1
    category: str = "General"


@dataclass
class AnalysisResult:
    score: int = 100
    findings: list[Finding] = field(default_factory=list)

    def add(
        self,
        title: str,
        description: str,
        priority: int = 1,
        category: str = "General",
    ):
        self.findings.append(
            Finding(
                title=title,
                description=description,
                priority=priority,
                category=category,
            )
        )

    def penalty(self, amount: int):
        self.score = max(0, self.score - amount)
