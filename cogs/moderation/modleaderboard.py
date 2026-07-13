import discord

from discord.ext import commands
from discord import app_commands

from services.statistics_service import StatisticsService
from services.embed_service import EmbedService
from services.colors import INFO


MEDALS = [
    "🥇",
    "🥈",
    "🥉"
]


class ModLeaderboard(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="modleaderboard",
        description="Wyświetla ranking moderatorów."
    )
    @app_commands.default_permissions(
        moderate_members=True
    )
    async def modleaderboard(
        self,
        interaction: discord.Interaction
    ):

        rows = StatisticsService.leaderboard(
            interaction.guild.id
        )

        embed = EmbedService.create(
            "🏆 Ranking moderatorów",
            INFO
        )

        if not rows:

            embed.description = (
                "Brak danych."
            )

        else:

            description = ""

            for index, row in enumerate(rows):

                medal = (
                    MEDALS[index]
                    if index < 3
                    else f"**{index + 1}.**"
                )

                total = (
                    row["bans"] +
                    row["kicks"] +
                    row["timeouts"] +
                    row["warns"]
                )

                description += (
                    f"{medal} <@{row['moderator_id']}>\n"
                    f"📈 **Łącznie:** {total}\n"
                    f"🔨 Bany: {row['bans']}\n"
                    f"👢 Kicki: {row['kicks']}\n"
                    f"⏳ Timeouty: {row['timeouts']}\n"
                    f"⚠ Warny: {row['warns']}\n\n"
                )

            embed.description = description

        await interaction.response.send_message(
            embed=embed
        )


async def setup(bot):
    await bot.add_cog(
        ModLeaderboard(bot)
    )
