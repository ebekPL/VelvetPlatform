from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class BackupModel:

    format: str

    version: str

    metadata: Dict

    guild: Dict

    roles: List = field(default_factory=list)

    categories: List = field(default_factory=list)

    channels: List = field(default_factory=list)
