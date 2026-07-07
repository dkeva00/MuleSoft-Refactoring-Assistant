from dataclasses import dataclass
import re


@dataclass
class ComplexityResult:

    score: int

    level: str

    metrics: dict


class DWComplexityAnalyzer:

    RULES = {

        "map": 5,

        "filter": 4,

        "pluck": 5,

        "reduce": 8,

        "groupBy": 8,

        "orderBy": 6,

        "distinctBy": 6,

        "if": 3,

        "else": 2,

        "match": 8,

        "update": 6,

        "fun": 10,

        "import": 5,

        "joinBy": 4,

        "flatten": 4,

        "++": 2

    }

    def analyze(self, script):

        if not script:

            return ComplexityResult(
                score=0,
                level="Resource",
                metrics={}
            )

        score = 0

        metrics = {}

        #
        # Líneas
        #

        lines = len([
            line
            for line in script.splitlines()
            if line.strip()
        ])

        metrics["lines"] = lines

        score += lines

        #
        # Buscar funciones DW
        #

        for keyword, weight in self.RULES.items():

            count = len(
                re.findall(
                    rf"\b{re.escape(keyword)}\b",
                    script
                )
            )

            metrics[keyword] = count

            score += count * weight

        #
        # Nivel
        #

        if score <= 10:

            level = "Very Low"

        elif score <= 25:

            level = "Low"

        elif score <= 45:

            level = "Medium"

        elif score <= 80:

            level = "High"

        else:

            level = "Very High"

        return ComplexityResult(

            score=score,

            level=level,

            metrics=metrics
        )