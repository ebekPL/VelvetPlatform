import discord

from discord.ext import commands
from discord import app_commands

from services.case_service import CaseService
from services.embed_service import EmbedService
from services.colors import SUCCESS, ERROR


class CaseClose(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="case_close",
        description="Zamyka sprawę."
    )
    @app_commands.default_permissions(
        moderate_members=True
    )
    async def case_close(
        self,
        interaction: discord.Interaction,
        case_id: int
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

        CaseService.close(
            case_id
        )

        embed = EmbedService.create(
            "✅ Sprawa zamknięta",
            SUCCESS
        )

        embed.description = (
            f"Case **#{case_id}** został oznaczony jako zamknięty."
        )

        await interaction.followup.send(
            embed=embed,
            ephemeral=True
        )


async def setup(bot):
    await bot.add_cog(
        CaseClose(bot)
    )
