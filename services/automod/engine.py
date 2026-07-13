import traceback
import discord

from services.logger_service import Logger
from services.automod.cache import AutoModCache
from services.automod.config_service import AutoModConfigService
from services.automod.detector_registry import DetectorRegistry
from services.automod.statistics_service import AutoModStatisticsService


class AutoModEngine:

    def __init__(self):
        self.cache = AutoModCache()
        self.detectors = DetectorRegistry.get()

    async def process(
        self,
        message: discord.Message
    ):

        config = AutoModConfigService.load(
            message.guild.id
        )

        if not config.get("enabled", True):
            return None

        self.cache.add(
            message.author.id,
            message.content
        )

        for detector in self.detectors:

            try:

                result = await detector.check(
                    message,
                    config,
                    self.cache
                )

            except Exception as e:

                Logger.error(
                    f"[Engine] {detector.__class__.__name__}: {e}"
                )

                traceback.print_exc()

                continue

            if result.triggered:

                AutoModStatisticsService.increment(
                    message.guild.id,
                    result.detector.value
                )

                return result

        return None
