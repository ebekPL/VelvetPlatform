import discord

from discord.ext import commands
from discord import app_commands

from services.warning_service import WarningService
from services.embed_service import EmbedService
from services.colors import SUCCESS, ERROR


class DeleteWarning(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="delwarn",
        description="Usuwa ostrzeżenie po ID."
    )
    @app_commands.default_permissions(
        moderate_members=True
    )
    async def delwarn(
        self,
        interaction: discord.Interaction,
        warning_id: int
    ):

        await interaction.response.defer(
            ephemeral=True
        )

        if not WarningService.exists(
            warning_id
        ):

            embed = EmbedService.create(
                "❌ Błąd",
                ERROR
            )

            embed.description = (
                "Nie znaleziono ostrzeżenia o podanym ID."
            )

            return await interaction.followup.send(
                embed=embed,
                ephemeral=True
            )

        WarningService.delete(
            warning_id
        )

        embed = EmbedService.create(
            "✅ Ostrzeżenie usunięte",
            SUCCESS
        )

        embed.description = (
            f"Pomyślnie usunięto ostrzeżenie **#{warning_id}**."
        )

        await interaction.followup.send(
            embed=embed,
            ephemeral=True
        )


async def setup(bot):
    await bot.add_cog(
        DeleteWarning(bot)
    )
