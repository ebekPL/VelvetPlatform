import re

import discord

from services.automod.detectors.base import BaseDetector
from services.automod.result import AutoModResult
from services.automod.enums import AutoModDetector


EMOJI_REGEX = re.compile(

    r"<a?:\w+:\d+>|[\U0001F300-\U0001FAFF]",

    re.UNICODE

)


class EmojiDetector(BaseDetector):

    async def check(

        self,

        message: discord.Message,

        config: dict,

        cache

    ) -> AutoModResult:

        settings = self.get_settings(

            config,

            "emojis"

        )

        if not self.is_enabled(settings):

            return AutoModResult()

        if self.is_ignored(

            "emojis",

            message

        ):

            return AutoModResult()

        limit = settings.get(

            "limit",

            8

        )

        emojis = EMOJI_REGEX.findall(

            message.content

        )

        if len(emojis) < limit:

            return AutoModResult()

        action = self.get_action(

            settings

        )

        return AutoModResult(

            triggered=True,

            detector=AutoModDetector.EMOJIS,

            action=action,

            reason=(
                f"Wykryto spam emoji "
                f"({len(emojis)}/{limit})"
            )

        )
