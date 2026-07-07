from dataclasses import dataclass


@dataclass
class MigrationRecommendation:

    score: int

    level: str

    reasons: list


class MigrationAdvisor:

    def analyze(self, component):

        score = 0

        reasons = []

        #
        # Inline
        #

        if component.inline:

            score += 40
            reasons.append("Inline DataWeave")

        #
        # Tamaño
        #

        if component.lines <= 10:

            score += 20
            reasons.append("Very Small Script")

        elif component.lines <= 25:

            score += 10
            reasons.append("Small Script")

        #
        # Categoría
        #

        if component.category.value == "Field Extraction":

            score += 10
            reasons.append("Simple Mapping")

        #
        # Complejidad
        #

        if component.complexity == "Very Low":

            score += 15
            reasons.append("Very Low Complexity")

        elif component.complexity == "Low":

            score += 10
            reasons.append("Low Complexity")

        #
        # Nivel
        #

        if score >= 90:

            level = "Automatic"

        elif score >= 70:

            level = "Recommended"

        elif score >= 40:

            level = "Manual Review"

        else:

            level = "Complex"

        return MigrationRecommendation(

            score=score,

            level=level,

            reasons=reasons
        )