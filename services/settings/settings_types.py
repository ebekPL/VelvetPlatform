from dataclasses import dataclass
from dataclasses import field


@dataclass
class BaseSetting:

    id: str

    name: str

    description: str

    depends_on: str | None = None

    depends_value = None


@dataclass
class ToggleSetting(BaseSetting):

    default: bool = False


@dataclass
class NumberSetting(BaseSetting):

    default: int = 0

    minimum: int = 0

    maximum: int = 100


@dataclass
class SelectSetting(BaseSetting):

    options: list[tuple[str, str]] = field(default_factory=list)

    default: str = ""


@dataclass
class ChannelSetting(BaseSetting):

    default: int | None = None


@dataclass
class RoleSetting(BaseSetting):

    default: int | None = None
