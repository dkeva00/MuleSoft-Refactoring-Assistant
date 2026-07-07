from enum import Enum

class DWComponentType(Enum):
    PAYLOAD = "set-payload"
    VARIABLE = "set-variable"
    ATTRIBUTES = "set-attributes"