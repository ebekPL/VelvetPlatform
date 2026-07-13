from dataclasses import dataclass, field


@dataclass
class DashboardCard:

    plugin_id: str

    title: str

    emoji: str

    description: str

    enabled: bool = True

    statistics: dict = field(
        default_factory=dict
    )
