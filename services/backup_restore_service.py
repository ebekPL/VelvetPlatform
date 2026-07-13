from services.restore_service import RestoreService
from services.backup_verify_service import BackupVerifyService


class BackupRestoreService:

    @staticmethod
    async def restore(
        guild,
        backup_path
    ):

        success, message = BackupVerifyService.verify(
            backup_path
        )

        if not success:
            raise Exception(message)

        return await RestoreService.restore(
            guild,
            str(backup_path)
        )
