import discord

from abc import ABC
from abc import abstractmethod

from services.automod.enums import AutoModAction
from services.automod.override_service import OverrideService


class BaseDetector(ABC):

    def is_ignored(
        self,
        detector: str,
        message: discord.Message
    ) -> bool:

        return OverrideService.is_ignored(
            detector,
            message
        )

    def get_settings(
        self,
        config: dict,
        detector: str
    ) -> dict:

        return config.get(
            detector,
            {}
        )

    def is_enabled(
        self,
        settings: dict
    ) -> bool:

        return settings.get(
            "enabled",
            True
        )

    def get_action(
        self,
        settings: dict
    ) -> AutoModAction:

        return AutoModAction(
            settings.get(
                "action",
                "delete"
            )
        )

    @abstractmethod
    async def check(
        self,
        message: discord.Message,
        config: dict,
        cache
    ):
        pass
