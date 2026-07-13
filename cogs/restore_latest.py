import time

import discord
from discord import app_commands
from discord.ext import commands

from services.logger_service import Logger
from services.latest_backup_service import LatestBackupService
from services.backup_restore_service import BackupRestoreService
from services.backup_log_service import BackupLogService


class RestoreLatest(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="restore_latest",
        description="Przywraca najnowszą kopię zapasową."
    )
    async def restore_latest(
        self,
        interaction: discord.Interaction
    ):

        start = time.perf_counter()

        await interaction.response.defer(
            thinking=True
        )

        backup = await LatestBackupService.get(
            interaction.guild.id
        )

        if backup is None:

            await interaction.followup.send(
                "❌ Brak dostępnych kopii zapasowych.",
                ephemeral=True
            )

            return

        try:

            Logger.info(
                f"Przywracanie najnowszego backupu '{backup.name}'."
            )

            await BackupRestoreService.restore(
                interaction.guild,
                backup
            )

            elapsed = time.perf_counter() - start

            await BackupLogService.restored(
                interaction.guild,
                interaction.user,
                backup.name,
                elapsed
            )

            Logger.success(
                f"Przywrócono backup '{backup.name}'."
            )

            await interaction.followup.send(
                (
                    "✅ Najnowsza kopia zapasowa została przywrócona.\n\n"
                    f"📦 Backup: `{backup.name}`\n"
                    f"⏱ Czas: `{elapsed:.2f}s`"
                )
            )

        except Exception as error:

            Logger.error(
                f"Błąd przywracania '{backup.name}': {error}"
            )

            await interaction.followup.send(
                "❌ Nie udało się przywrócić najnowszej kopii zapasowej.",
                ephemeral=True
            )


async def setup(bot):

    await bot.add_cog(
        RestoreLatest(bot)
    )
