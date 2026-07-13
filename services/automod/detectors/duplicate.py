import time
from difflib import SequenceMatcher

import discord

from services.automod.detectors.base import BaseDetector
from services.automod.result import AutoModResult
from services.automod.enums import AutoModDetector


class DuplicateDetector(BaseDetector):

    async def check(
        self,
        message: discord.Message,
        config: dict,
        cache
    ) -> AutoModResult:

        settings = self.get_settings(
            config,
            "duplicate"
        )

        if not self.is_enabled(settings):
            return AutoModResult()

        if self.is_ignored(
            "duplicate",
            message
        ):
            return AutoModResult()

        limit = settings.get("limit", 3)
        window = settings.get("window", 10)

        action = self.get_action(
            settings
        )

        now = time.time()

        similar = 0

        for timestamp, content in cache.get(
            message.author.id
        ):

            if now - timestamp > window:
                continue

            ratio = SequenceMatcher(
                None,
                message.content.lower(),
                content.lower()
            ).ratio()

            if ratio >= 0.90:
                similar += 1

        if similar >= limit:

            return AutoModResult(

                triggered=True,

                detector=AutoModDetector.DUPLICATE,

                action=action,

                reason=(
                    f"Wykryto {similar} "
                    f"podobnych wiadomości."
                )

            )

        return AutoModResult()
