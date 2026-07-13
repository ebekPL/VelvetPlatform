import discord

from discord.ext import commands
from discord import app_commands

from services.warning_service import WarningService
from services.embed_service import EmbedService
from services.colors import SUCCESS


class ClearWarnings(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="clearwarnings",
        description="Usuwa wszystkie ostrzeżenia użytkownika."
    )
    @app_commands.default_permissions(
        moderate_members=True
    )
    async def clearwarnings(
        self,
        interaction: discord.Interaction,
        member: discord.Member
    ):

        await interaction.response.defer(
            ephemeral=True
        )

        count = WarningService.count(
            interaction.guild.id,
            member.id
        )

        WarningService.clear(
            interaction.guild.id,
            member.id
        )

        embed = EmbedService.create(
            "✅ Ostrzeżenia usunięte",
            SUCCESS
        )

        embed.description = (
            f"Usunięto **{count}** ostrzeżeń użytkownika "
            f"{member.mention}."
        )

        await interaction.followup.send(
            embed=embed,
            ephemeral=True
        )


async def setup(bot):
    await bot.add_cog(
        ClearWarnings(bot)
    )
