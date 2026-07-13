import discord

from discord.ext import commands
from discord import app_commands

from services.case_service import CaseService
from services.embed_service import EmbedService
from services.colors import SUCCESS, ERROR


class CaseEdit(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="case_edit",
        description="Zmienia powód sprawy."
    )
    @app_commands.default_permissions(
        moderate_members=True
    )
    async def case_edit(
        self,
        interaction: discord.Interaction,
        case_id: int,
        reason: str
    ):

        await interaction.response.defer(
            ephemeral=True
        )

        if not CaseService.exists(case_id):

            embed = EmbedService.create(
                "❌ Nie znaleziono sprawy",
                ERROR
            )

            return await interaction.followup.send(
                embed=embed,
                ephemeral=True
            )

        CaseService.edit_reason(
            case_id,
            reason
        )

        embed = EmbedService.create(
            "✅ Powód zaktualizowany",
            SUCCESS
        )

        embed.description = (
            f"Case **#{case_id}** został zaktualizowany."
        )

        await interaction.followup.send(
            embed=embed,
            ephemeral=True
        )


async def setup(bot):
    await bot.add_cog(
        CaseEdit(bot)
    )
