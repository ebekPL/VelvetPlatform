from dataclasses import dataclass, field


@dataclass
class ChannelModel:

    id: int

    type: str

    name: str

    position: int

    category: str | None

    overwrites: list = field(default_factory=list)

    settings: dict = field(default_factory=dict)from dataclasses import dataclass, field


