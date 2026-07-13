import discord

from services.automod.detectors.base import BaseDetector
from services.automod.result import AutoModResult
from services.automod.enums import AutoModDetector


class AttachmentDetector(BaseDetector):

    async def check(
        self,
        message: discord.Message,
        config: dict,
        cache
    ) -> AutoModResult:

        settings = self.get_settings(
            config,
            "attachments"
        )

        if not self.is_enabled(settings):
            return AutoModResult()

        if self.is_ignored(
            "attachments",
            message
        ):
            return AutoModResult()

        limit = settings.get(
            "limit",
            3
        )

        if len(message.attachments) < limit:
            return AutoModResult()

        action = self.get_action(
            settings
        )

        return AutoModResult(

            triggered=True,

            detector=AutoModDetector.ATTACHMENTS,

            action=action,

            reason=(
                f"Wykryto spam załącznikami "
                f"({len(message.attachments)}/{limit})"
            )

        )
