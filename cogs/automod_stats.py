import discord

from discord import app_commands
from discord.ext import commands

from services.automod.statistics_service import (
    AutoModStatisticsService
)


class AutoModStats(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="automod_stats",
        description="Wyświetla statystyki AutoModa."
    )
    @app_commands.default_permissions(
        administrator=True
    )
    async def automod_stats(
        self,
        interaction: discord.Interaction
    ):

        stats = AutoModStatisticsService.load(
            interaction.guild.id
        )

        embed = discord.Embed(
            title="📊 Statystyki AutoModa",
            color=discord.Color.blurple()
        )

        if not stats:

            embed.description = (
                "Brak zarejestrowanych naruszeń."
            )

        else:

            total = 0

            for detector, amount in sorted(
                stats.items()
            ):

                total += amount

                embed.add_field(
                    name=detector.capitalize(),
                    value=str(amount),
                    inline=True
                )

            embed.set_footer(
                text=f"Łącznie wykryto {total} naruszeń."
            )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )


async def setup(bot):

    await bot.add_cog(
        AutoModStats(bot)
    )
