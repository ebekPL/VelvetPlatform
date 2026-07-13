import discord
from discord.ext import commands
from discord import app_commands

from services.backup_list_service import BackupListService
from ui.backup.main_view import BackupMainView
from ui.backup.renderer import BackupRenderer


class Backups(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="backups",
        description="Wyświetla listę kopii zapasowych."
    )
    async def backups(
        self,
        interaction: discord.Interaction
    ):

        backups = BackupListService.get_backups(
            interaction.guild.id
        )

        if not backups:

            await interaction.response.send_message(
                "❌ Brak dostępnych kopii zapasowych.",
                ephemeral=True
            )

            return

        await interaction.response.send_message(
            embed=BackupRenderer.list(backups),
            view=BackupMainView(
                interaction.guild,
                backups
            ),
            ephemeral=True
        )


async def setup(bot):

    await bot.add_cog(
        Backups(bot)
    )
