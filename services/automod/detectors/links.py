import re

import discord

from services.automod.detectors.base import BaseDetector
from services.automod.result import AutoModResult
from services.automod.enums import AutoModDetector


URL_REGEX = re.compile(
    r"(https?://|www\.)\S+",
    re.IGNORECASE
)


class LinkDetector(BaseDetector):

    async def check(
        self,
        message: discord.Message,
        config: dict,
        cache
    ) -> AutoModResult:

        settings = self.get_settings(
            config,
            "links"
        )

        if not self.is_enabled(settings):
            return AutoModResult()

        if self.is_ignored(
            "links",
            message
        ):
            return AutoModResult()

        action = self.get_action(
            settings
        )

        if URL_REGEX.search(
            message.content
        ):

            return AutoModResult(

                triggered=True,

                detector=AutoModDetector.LINKS,

                action=action,

                reason="Wykryto link."

            )

        return AutoModResult()
