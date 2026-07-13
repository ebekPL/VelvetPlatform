import discord
from discord import app_commands
from discord.ext import commands

from services.logger_service import Logger
from services.backup_service import BackupService
from services.backup_log_service import BackupLogService


class Backup(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="backup",
        description="Tworzy kopię zapasową serwera."
    )
    @app_commands.default_permissions(
        administrator=True
    )
    async def backup(
        self,
        interaction: discord.Interaction
    ):

        await interaction.response.defer(
            thinking=True
        )

        try:

            path = await BackupService.create_backup(
                interaction.guild,
                interaction.user
            )

            await interaction.followup.send(
                content="✅ Kopia zapasowa została utworzona pomyślnie.",
                file=discord.File(path)
            )

            await BackupLogService.created(
                interaction.guild,
                interaction.user,
                path.name
            )

            Logger.success(
                f"Backup utworzony: {interaction.guild.name} ({path.name})"
            )

        except Exception as error:

            Logger.error(
                f"Nie udało się utworzyć backupu: {error}"
            )

            await interaction.followup.send(
                "❌ Nie udało się utworzyć kopii zapasowej. Sprawdź logi serwera.",
                ephemeral=True
            )


async def setup(bot):

    await bot.add_cog(
        Backup(bot)
    )
