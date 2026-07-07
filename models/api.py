from dataclasses import dataclass, field
from typing import List

from models.flow import FlowInfo

@dataclass
class ApiInfo:

    name: str

    path: str

    flows: List[FlowInfo] = field(default_factory=list)