from models.dw_category import DWCategory


class DWClassifier:

    def classify(self, script: str) -> DWCategory:

        if not script:
            return DWCategory.UNKNOWN

        text = script.lower()

        # Pass Through
        if text.strip().endswith("---\npayload"):
            return DWCategory.PASS_THROUGH

        # Field Extraction
        if "payload." in text and " map " not in text:
            return DWCategory.FIELD_EXTRACTION

        # Collection
        if " map " in text:
            return DWCategory.COLLECTION_MAPPING

        # Filter
        if " filter " in text:
            return DWCategory.FILTER

        # Reduce
        if " reduce " in text:
            return DWCategory.REDUCE

        # Conditional
        if " if " in text:
            return DWCategory.CONDITIONAL

        # Update
        if " update " in text:
            return DWCategory.UPDATE

        # Read
        if "read(" in text:
            return DWCategory.READ

        # Write
        if "write(" in text:
            return DWCategory.WRITE

        return DWCategory.UNKNOWN