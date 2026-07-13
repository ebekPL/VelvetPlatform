from pathlib import Path

from ui.core.view_manager import ViewManager
from ui.backup.renderer import BackupRenderer

from services.backup_list_service import BackupListService
from services.backup_delete_service import BackupDeleteService
from services.backup_restore_service import BackupRestoreService


class BackupController:

    @staticmethod
    async def show(
        interaction
    ):

        from ui.backup.main_view import BackupMainView

        backups = BackupListService.get_backups(
            interaction.guild.id
        )

        if not backups:

            if interaction.response.is_done():

                await interaction.followup.send(
                    "❌ Brak dostępnych kopii zapasowych.",
                    ephemeral=True
                )

            else:

                await interaction.response.send_message(
                    "❌ Brak dostępnych kopii zapasowych.",
                    ephemeral=True
                )

            return

        await ViewManager.show(
            interaction,
            embed=BackupRenderer.list(
                backups
            ),
            view=BackupMainView(
                interaction.guild,
                backups
            )
        )

    @staticmethod
    async def show_list(
        interaction,
        backups,
        view
    ):

        await ViewManager.show(
            interaction,
            embed=BackupRenderer.list(
                backups
            ),
            view=view
        )

    @staticmethod
    async def show_details(
        interaction,
        backup_path,
        view
    ):

        await ViewManager.show(
            interaction,
            embed=BackupRenderer.details(
                backup_path
            ),
            view=view
        )

    @staticmethod
    async def restore(
        interaction,
        guild,
        backup_path,
        view
    ):

        success = True

        try:

            await BackupRestoreService.restore(
                guild,
                backup_path
            )

        except Exception:

            success = False

        embed = BackupRenderer.details(
            backup_path
        )

        embed.description = (
            "✅ Backup został pomyślnie przywrócony."
            if success
            else "❌ Nie udało się przywrócić backupu."
        )

        await ViewManager.show(
            interaction,
            embed=embed,
            view=view
        )

    @staticmethod
    async def delete(
        interaction,
        guild,
        backup_path,
        filename,
        view
    ):

        success, message = await BackupDeleteService.delete(
            guild,
            backup_path,
            filename
        )

        embed = BackupRenderer.details(
            backup_path
        )

        embed.description = (
            "✅ " + message
            if success
            else "❌ " + message
        )

        await ViewManager.show(
            interaction,
            embed=embed,
            view=view
        )
