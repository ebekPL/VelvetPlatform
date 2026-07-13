import re

import discord

from services.automod.detectors.base import BaseDetector
from services.automod.result import AutoModResult
from services.automod.enums import AutoModDetector


INVITE_REGEX = re.compile(
    r"(https?://)?(www\.)?(discord\.gg|discord\.com/invite)/[A-Za-z0-9-]+",
    re.IGNORECASE
)


class InviteDetector(BaseDetector):

    async def check(
        self,
        message: discord.Message,
        config: dict,
        cache
    ) -> AutoModResult:

        settings = self.get_settings(
            config,
            "invites"
        )

        if not self.is_enabled(settings):
            return AutoModResult()

        if self.is_ignored(
            "invites",
            message
        ):
            return AutoModResult()

        action = self.get_action(
            settings
        )

        if INVITE_REGEX.search(
            message.content
        ):

            return AutoModResult(

                triggered=True,

                detector=AutoModDetector.INVITES,

                action=action,

                reason="Wykryto zaproszenie Discord."

            )

        return AutoModResult()
