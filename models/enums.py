from enum import Enum


class DWComponentType(Enum):
    PAYLOAD = "Payload"
    VARIABLE = "Variable"
    ATTRIBUTES = "Attributes"


class DWCategory(Enum):
    FIELD_EXTRACTION = "Field Extraction"
    ENRICHMENT = "Enrichment"
    AGGREGATION = "Aggregation"
    FILTERING = "Filtering"
    CONDITIONAL = "Conditional"
    UNKNOWN = "Unknown"