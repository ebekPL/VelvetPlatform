import time
import discord

from services.automod.detectors.base import BaseDetector
from services.automod.result import AutoModResult
from services.automod.enums import AutoModDetector


class FloodDetector(BaseDetector):

    async def check(
        self,
        message: discord.Message,
        config: dict,
        cache
    ) -> AutoModResult:

        settings = self.get_settings(
            config,
            "flood"
        )

        if not self.is_enabled(settings):
            return AutoModResult()

        if self.is_ignored(
            "flood",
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
            msg
            for msg in cache.get(
                message.author.id
            )
            if now - msg[0] <= window
        ]

        if len(recent) >= limit:

            return AutoModResult(
                triggered=True,
                detector=AutoModDetector.FLOOD,
                action=action,
                reason=(
                    f"Wykryto flood "
                    f"({len(recent)}/{limit})"
                )
            )

        return AutoModResult()
