import os
import time

import discord
from discord import app_commands
from discord.ext import commands

from services.logger_service import Logger
from services.restore_service import RestoreService
from services.backup_log_service import BackupLogService


class Restore(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="restore",
        description="Przywraca kopię zapasową serwera."
    )
    @app_commands.describe(
        file="Plik kopii zapasowej (.velvet)"
    )
    async def restore(
        self,
        interaction: discord.Interaction,
        file: discord.Attachment
    ):

        await interaction.response.defer(
            thinking=True
        )

        path = f"temp_{interaction.guild.id}.velvet"

        start = time.perf_counter()

        try:

            Logger.info(
                f"Rozpoczynam przywracanie backupu '{file.filename}'."
            )

            await file.save(path)

            await RestoreService.restore(
                interaction.guild,
                path
            )

            elapsed = time.perf_counter() - start

            await interaction.followup.send(
                (
                    "✅ Kopia zapasowa została pomyślnie przywrócona.\n\n"
                    f"⏱ Czas operacji: `{elapsed:.2f}s`"
                )
            )

            await BackupLogService.restored(
                interaction.guild,
                interaction.user,
                file.filename,
                elapsed
            )

            Logger.success(
                f"Backup '{file.filename}' został przywrócony."
            )

        except Exception as error:

            Logger.error(
                f"Błąd przywracania backupu '{file.filename}': {error}"
            )

            await interaction.followup.send(
                "❌ Nie udało się przywrócić kopii zapasowej. Sprawdź logi serwera.",
                ephemeral=True
            )

        finally:

            if os.path.exists(path):
                os.remove(path)


async def setup(bot):

    await bot.add_cog(
        Restore(bot)
    )
