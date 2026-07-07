from collections import Counter


class Assessment:

    def generate(self, api):

        summary = {}

        components = []

        for flow in api.flows:

            for tm in flow.transform_messages:

                components.extend(tm.components)

        summary["total_components"] = len(components)

        summary["inline"] = len([
            c for c in components
            if c.inline
        ])

        summary["resource"] = len([
            c for c in components
            if not c.inline
        ])

        summary["categories"] = Counter(
            c.category.value
            for c in components
        )

        summary["complexity"] = Counter(
            c.complexity
            for c in components
        )

        return summary