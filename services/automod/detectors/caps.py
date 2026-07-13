import discord

from services.automod.detectors.base import BaseDetector
from services.automod.result import AutoModResult
from services.automod.enums import AutoModDetector


class CapsDetector(BaseDetector):

    async def check(
        self,
        message: discord.Message,
        config: dict,
        cache
    ) -> AutoModResult:

        settings = self.get_settings(
            config,
            "caps"
        )

        if not self.is_enabled(settings):
            return AutoModResult()

        if self.is_ignored(
            "caps",
            message
        ):
            return AutoModResult()

        text = message.content

        letters = [
            c
            for c in text
            if c.isalpha()
        ]

        if len(letters) < 5:
            return AutoModResult()

        upper = sum(
            1
            for c in letters
            if c.isupper()
        )

        percent = (upper / len(letters)) * 100

        threshold = settings.get(
            "percent",
            70
        )

        if percent < threshold:
            return AutoModResult()

        action = self.get_action(
            settings
        )

        return AutoModResult(

            triggered=True,

            detector=AutoModDetector.CAPS,

            action=action,

            reason=(
                f"Za dużo wielkich liter "
                f"({percent:.0f}%)"
            )

        )
