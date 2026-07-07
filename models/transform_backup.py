from dataclasses import dataclass

@dataclass
class TransformInfo:

    project: str

    xml_file: str

    flow: str

    transform_name: str

    inline: bool

    resource: str

    script: str

    output: str

    lines: int

    category: str

    complexity: str

    recommendation: str