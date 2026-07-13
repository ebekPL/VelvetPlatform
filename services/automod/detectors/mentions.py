import discord

from services.automod.detectors.base import BaseDetector
from services.automod.result import AutoModResult
from services.automod.enums import AutoModDetector


class MentionDetector(BaseDetector):

    async def check(
        self,
        message: discord.Message,
        config: dict,
        cache
    ) -> AutoModResult:

        settings = self.get_settings(
            config,
            "mentions"
        )

        if not self.is_enabled(settings):
            return AutoModResult()

        if self.is_ignored(
            "mentions",
            message
        ):
            return AutoModResult()

        limit = settings.get(
            "limit",
            5
        )

        if len(message.mentions) < limit:
            return AutoModResult()

        action = self.get_action(
            settings
        )

        return AutoModResult(

            triggered=True,

            detector=AutoModDetector.MENTIONS,

            action=action,

            reason=(
                f"Wykryto mass mention "
                f"({len(message.mentions)}/{limit})"
            )

        )
