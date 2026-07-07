import json
from pathlib import Path


class JsonExporter:

    def export(self, api, summary, duplicates):

        output = {

            "api": api.name,

            "flows": [],

            "summary": summary,

            "duplicates": []

        }

        #
        # Flows
        #

        for flow in api.flows:

            flow_json = {

                "name": flow.name,

                "transformMessages": []

            }

            for tm in flow.transform_messages:

                tm_json = {

                    "name": tm.name,

                    "components": []

                }

                for component in tm.components:

                    tm_json["components"].append({

                        "type": component.component_type.name,

                        "category": component.category.value,

                        "lines": component.lines,

                        "complexity": component.complexity,

                        "score": component.complexity_score,

                        "inline": component.inline,

                        "resource": component.resource,

                        "hash": component.hash

                    })

                flow_json["transformMessages"].append(tm_json)

            output["flows"].append(flow_json)

        #
        # Duplicados
        #

        for hash_value, comps in duplicates.items():

            output["duplicates"].append({

                "hash": hash_value,

                "count": len(comps)

            })

        output_dir = Path("reports")

        output_dir.mkdir(exist_ok=True)

        with open(

            output_dir / f"{api.name}.json",

            "w",

            encoding="utf-8"

        ) as file:

            json.dump(

                output,

                file,

                indent=4,

                ensure_ascii=False

            )

        print()

        print("Reporte generado:")

        print(output_dir / f"{api.name}.json")