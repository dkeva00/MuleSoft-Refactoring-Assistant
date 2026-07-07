from dataclasses import dataclass, field
from typing import List

from models.dw_component import DWComponent

@dataclass
class TransformMessageInfo:

    name: str

    file: str

    components: List[DWComponent] = field(default_factory=list)