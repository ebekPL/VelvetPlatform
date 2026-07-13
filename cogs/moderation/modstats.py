import discord

from discord.ext import commands
from discord import app_commands

from services.statistics_service import StatisticsService
from services.embed_service import EmbedService
from services.colors import INFO


class ModStats(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="modstats",
        description="Wyświetla statystyki moderatora."
    )
    @app_commands.default_permissions(
        moderate_members=True
    )
    async def modstats(
        self,
        interaction: discord.Interaction,
        moderator: discord.Member | None = None
    ):

        moderator = moderator or interaction.user

        stats = StatisticsService.get(
            interaction.guild.id,
            moderator.id
        )

        bans = stats["bans"]
        kicks = stats["kicks"]
        timeouts = stats["timeouts"]
        warns = stats["warns"]

        total = (
            bans +
            kicks +
            timeouts +
            warns
        )

        embed = EmbedService.create(
            f"📊 Statystyki • {moderator}",
            INFO
        )

        embed.set_thumbnail(
            url=moderator.display_avatar.url
        )

        embed.add_field(
            name="🔨 Bany",
            value=str(bans),
            inline=True
        )

        embed.add_field(
            name="👢 Kicki",
            value=str(kicks),
            inline=True
        )

        embed.add_field(
            name="⏳ Timeouty",
            value=str(timeouts),
            inline=True
        )

        embed.add_field(
            name="⚠ Ostrzeżenia",
            value=str(warns),
            inline=True
        )

        embed.add_field(
            name="📈 Łącznie",
            value=str(total),
            inline=False
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )


async def setup(bot):
    await bot.add_cog(ModStats(bot))
