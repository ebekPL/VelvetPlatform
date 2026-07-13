from dataclasses import dataclass

from services.automod.enums import (
    AutoModAction,
    AutoModDetector
)


@dataclass
class AutoModResult:

    triggered: bool = False

    detector: AutoModDetector | None = None

    action: AutoModAction = AutoModAction.NONE

    reason: str = ""

    duration: int | None = None
