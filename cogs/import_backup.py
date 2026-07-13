from pathlib import Path

import discord
from discord.ext import commands
from discord import app_commands

from services.logger_service import Logger
from services.backup_upload_service import BackupUploadService
from services.backup_log_service import BackupLogService


class ImportBackup(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="import_backup",
        description="Importuje kopię zapasową (.velvet)."
    )
    async def import_backup(
        self,
        interaction: discord.Interaction,
        attachment: discord.Attachment
    ):

        await interaction.response.defer(
            thinking=True
        )

        if not attachment.filename.endswith(".velvet"):

            await interaction.followup.send(
                "❌ Możesz importować wyłącznie pliki `.velvet`.",
                ephemeral=True
            )

            return

        temp = Path("temp")
        temp.mkdir(exist_ok=True)

        path = temp / attachment.filename

        try:

            Logger.info(
                f"Import backupu '{attachment.filename}'."
            )

            await attachment.save(path)

            destination = BackupUploadService.save(
                interaction.guild,
                path
            )

            await BackupLogService.imported(
                interaction.guild,
                interaction.user,
                destination.name
            )

            Logger.success(
                f"Zaimportowano backup '{destination.name}'."
            )

            await interaction.followup.send(
                (
                    "✅ Kopia zapasowa została pomyślnie zaimportowana.\n\n"
                    f"📦 `{destination.name}`"
                )
            )

        except Exception as error:

            Logger.error(
                f"Błąd importu backupu: {error}"
            )

            await interaction.followup.send(
                "❌ Nie udało się zaimportować kopii zapasowej.",
                ephemeral=True
            )

        finally:

            path.unlink(
                missing_ok=True
            )


async def setup(bot):

    await bot.add_cog(
        ImportBackup(bot)
    )
