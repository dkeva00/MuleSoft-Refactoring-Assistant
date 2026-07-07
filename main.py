import sys

from scanner.scanner import Scanner
from scanner.parser import Parser
from assessment.assessment import Assessment
from analyzer.duplicate_detector import DuplicateDetector
from exporter.json_exporter import JsonExporter

def main():

    if len(sys.argv) < 2:
        print("Usage:")
        print("python main.py <project_path>")
        return

    project = sys.argv[1]

    scanner = Scanner(project)

    result = scanner.scan()

    parser = Parser()

    api = parser.parse_api(
        project,
        result["xml"]
    )

    assessment = Assessment()
    summary = assessment.generate(api)
    duplicates = DuplicateDetector().analyze(api)

    print()
    print("=" * 70)
    print("DUPLICADOS")
    print("=" * 70)

    if not duplicates:

        print("No se encontraron DataWeaves duplicados.")

    else:

        for hash_value, components in duplicates.items():

            print()

            print(f"Hash: {hash_value[:12]}...")

            print(f"Repeticiones: {len(components)}")

            for item in components:

                print(

                    f"   {item['flow']}"

                    f" -> {item['transform']}"

                )

    for flow in api.flows:

        print(f"\nFlow: {flow.name}")

        for tm in flow.transform_messages:

            print(f"  Transform Message: {tm.name}")

            for component in tm.components:

                print(
                    f"{component.component_type.name}"
                    f" | {component.category.value}"
                    f" | {component.lines} líneas"
                    f" | Complejidad: {component.complexity}"
                    f" ({component.complexity_score})"
                )

    print("\n")
    print("=" * 60)
    print("ASSESSMENT")
    print("=" * 60)

    print(f"Total componentes : {summary['total_components']}")
    print(f"Inline            : {summary['inline']}")
    print(f"Resources         : {summary['resource']}")

    print("\nCategorías")

    for k, v in summary["categories"].items():

        print(f"  {k:<25} {v}")

    print("\nComplejidad")

    for k, v in summary["complexity"].items():

        print(f"  {k:<15} {v}")
    
    JsonExporter().export(
        api,

        summary,

        duplicates

    )

# ← FUERA de la función
if __name__ == "__main__":
    main()