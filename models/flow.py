from dataclasses import dataclass, field
from typing import List

from models.transform_message import TransformMessageInfo

@dataclass
class FlowInfo:

    name: str

    file: str

    transform_messages: List[TransformMessageInfo] = field(default_factory=list)