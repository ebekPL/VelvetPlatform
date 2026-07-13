import time
import discord

from services.automod.detectors.base import BaseDetector
from services.automod.result import AutoModResult
from services.automod.enums import AutoModDetector


class SpamDetector(BaseDetector):

    async def check(
        self,
        message: discord.Message,
        config: dict,
        cache
    ) -> AutoModResult:

        settings = self.get_settings(
            config,
            "spam"
        )

        if not self.is_enabled(settings):
            return AutoModResult()

        if self.is_ignored(
            "spam",
            message
        ):
            return AutoModResult()

        limit = settings.get("limit", 5)
        window = settings.get("window", 5)

        action = self.get_action(
            settings
        )

        now = time.time()

        recent = [
            content
            for timestamp, content in cache.get(
                message.author.id
            )
            if now - timestamp <= window
        ]

        if len(recent) < limit:
            return AutoModResult()

        repeated = recent.count(
            message.content
        )

        if repeated >= limit:

            return AutoModResult(

                triggered=True,

                detector=AutoModDetector.SPAM,

                action=action,

                reason=(
                    f"Wykryto spam "
                    f"({repeated}/{limit})"
                )

            )

        return AutoModResult()
