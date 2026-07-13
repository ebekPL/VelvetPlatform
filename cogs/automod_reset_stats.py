import discord

from discord import app_commands
from discord.ext import commands

from services.automod.statistics_service import (
    AutoModStatisticsService
)


class AutoModResetStats(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="automod_reset_stats",
        description="Resetuje statystyki AutoModa."
    )
    @app_commands.default_permissions(
        administrator=True
    )
    async def automod_reset_stats(
        self,
        interaction: discord.Interaction
    ):

        AutoModStatisticsService.reset(
            interaction.guild.id
        )

        await interaction.response.send_message(
            "✅ Statystyki AutoModa zostały zresetowane.",
            ephemeral=True
        )


async def setup(bot):

    await bot.add_cog(
        AutoModResetStats(bot)
    )
