from collections import defaultdict


class DuplicateDetector:

    def analyze(self, api):

        duplicated = defaultdict(list)

        for flow in api.flows:

            for tm in flow.transform_messages:

                for component in tm.components:

                    duplicated[component.hash].append({

                        "flow": flow.name,

                        "transform": tm.name,

                        "component": component

                    })

        return {

            h: values

            for h, values in duplicated.items()

            if len(values) > 1
        }
    
    