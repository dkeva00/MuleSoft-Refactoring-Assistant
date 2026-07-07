from enum import Enum


class DWCategory(Enum):

    PASS_THROUGH = "Pass Through"

    FIELD_EXTRACTION = "Field Extraction"

    OBJECT_MAPPING = "Object Mapping"

    COLLECTION_MAPPING = "Collection Mapping"

    FILTER = "Filter"

    REDUCE = "Reduce"

    CONDITIONAL = "Conditional"

    UPDATE = "Update"

    LOOKUP = "Lookup"

    READ = "Read"

    WRITE = "Write"

    ATTRIBUTE_MAPPING = "Attribute Mapping"

    VARIABLE_MAPPING = "Variable Mapping"

    ERROR_MAPPING = "Error Mapping"

    CONSTANT = "Constant"

    UNKNOWN = "Unknown"