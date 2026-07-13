from dataclasses import dataclass, field


@dataclass
class RoleModel:

    id: int

    name: str

    color: int

    permissions: list = field(default_factory=list)

    position: int = 0

    hoist: bool = False

    mentionable: bool = False
