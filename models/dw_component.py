@dataclass
class DWComponent:

    component_type: DWComponentType

    name: str

    output: str

    inline: bool

    resource: str

    script: str

    lines: int

    category: DWCategory

    complexity: str = ""

    complexity_score: int = 0

    hash: str = ""