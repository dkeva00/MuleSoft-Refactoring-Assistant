from pathlib import Path

class Scanner:

    def __init__(self, root_path: str):
        self.root = Path(root_path) / "src" / "main" / "mule"

    def scan(self):

        result = {
            "xml": [],
            "raml": [],
            "dwl": [],
            "yaml": [],
            "properties": []
        }

        for file in self.root.rglob("*"):

            if not file.is_file():
                continue

            suffix = file.suffix.lower()

            if suffix == ".xml":
                result["xml"].append(file)

            elif suffix == ".raml":
                result["raml"].append(file)

            elif suffix == ".dwl":
                result["dwl"].append(file)

            elif suffix in [".yaml", ".yml"]:
                result["yaml"].append(file)

            elif suffix == ".properties":
                result["properties"].append(file)

        return result