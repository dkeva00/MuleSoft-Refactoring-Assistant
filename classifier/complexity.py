from dataclasses import dataclass


@dataclass
class ComplexityResult:

    score: int

    level: str

    metrics: dict

class DWComplexityAnalyzer:

    def analyze(self, script):
        ...