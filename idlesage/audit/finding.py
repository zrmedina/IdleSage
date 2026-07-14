from dataclasses import dataclass


@dataclass
class Finding:

    severity: str
    title: str
    description: str