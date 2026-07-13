import discord
from discord.ext import commands
from discord import app_commands

from services.backup_list_service import BackupListService
from ui.backup.compare_view import BackupCompareView


class BackupCompare(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="backup_compare",
        description="Porównuje dwie kopie zapasowe."
    )
    async def backup_compare(
        self,
        interaction: discord.Interaction
    ):

        backups = BackupListService.get_backups(
            interaction.guild.id
        )

        if len(backups) < 2:

            await interaction.response.send_message(
                "❌ Potrzebujesz co najmniej dwóch backupów.",
                ephemeral=True
            )

            return

        await interaction.response.send_message(
            "📦 Wybierz dwa backupy do porównania.",
            view=BackupCompareView(
                interaction.guild,
                backups
            ),
            ephemeral=True
        )


async def setup(bot):

    await bot.add_cog(
        BackupCompare(bot)
    )
