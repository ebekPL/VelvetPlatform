import discord
from discord.ext import commands

from services.logger_service import Logger
from services.automod.filter import AutoModFilter
from services.automod.engine import AutoModEngine
from services.automod.action_executor import AutoModActionExecutor


class AutoMod(commands.Cog):

    def __init__(self, bot):
        self.bot = bot
        self.engine = AutoModEngine()
        self.executor = AutoModActionExecutor()

    @commands.Cog.listener()
    async def on_message(
        self,
        message: discord.Message
    ):

        if not await AutoModFilter.should_process(message):
            return

        result = await self.engine.process(message)

        if result is None:
            return

        await self.executor.execute(
            message,
            result
        )

    @commands.Cog.listener()
    async def on_ready(self):

        Logger.success(
            "AutoMod Engine został uruchomiony."
        )


async def setup(bot):

    await bot.add_cog(
        AutoMod(bot)
    )
