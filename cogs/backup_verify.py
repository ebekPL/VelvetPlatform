import discord
from discord.ext import commands
from discord import app_commands

from services.logger_service import Logger
from services.latest_backup_service import LatestBackupService
from services.backup_verify_service import BackupVerifyService


class BackupVerify(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="backup_verify",
        description="Sprawdza poprawność najnowszej kopii zapasowej."
    )
    async def backup_verify(
        self,
        interaction: discord.Interaction
    ):

        await interaction.response.defer(
            thinking=True
        )

        backup = await LatestBackupService.get(
            interaction.guild.id
        )

        if backup is None:

            await interaction.followup.send(
                "❌ Nie znaleziono żadnych kopii zapasowych.",
                ephemeral=True
            )

            return

        Logger.info(
            f"Weryfikacja backupu '{backup.name}'."
        )

        success, message = BackupVerifyService.verify(
            backup
        )

        if success:

            Logger.success(
                f"Backup '{backup.name}' jest poprawny."
            )

            await interaction.followup.send(
                (
                    "✅ Kopia zapasowa jest poprawna.\n\n"
                    f"📦 `{backup.name}`"
                )
            )

        else:

            Logger.warning(
                f"Backup '{backup.name}' nie przeszedł weryfikacji."
            )

            await interaction.followup.send(
                (
                    "❌ Kopia zapasowa jest uszkodzona.\n\n"
                    f"{message}"
                )
            )


async def setup(bot):

    await bot.add_cog(
        BackupVerify(bot)
    )
