from dataclasses import dataclass

from models.enums import DWComponentType
from models.dw_category import DWCategory


@dataclass
class DWComponent:

    component_type: DWComponentType
    name: str
    output: str

    inline: bool
    resource: str

    script: str
    hash: str

    lines: int

    category: DWCategory

    complexity: str = ""
    complexity_score: int = 0

    migration_score: int = 0
    migration_level: str = ""
    migration_reasons: list = None

    id: str = ""