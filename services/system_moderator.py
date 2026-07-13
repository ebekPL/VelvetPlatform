from dataclasses import dataclass


@dataclass(frozen=True)
class SystemModerator:

    id: int = 0

    name: str = "AutoMod"

    system: bool = True


SYSTEM_MODERATOR = SystemModerator()
