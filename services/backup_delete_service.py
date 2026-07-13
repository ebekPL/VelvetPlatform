from repositories.backup_repository import BackupRepository
from services.logger_service import Logger


class BackupDeleteService:

    @staticmethod
    async def delete(
        guild,
        backup_path,
        filename
    ):

        if backup_path is None:
            return False, "Nie znaleziono backupu."

        if not backup_path.exists():
            return False, "Plik backupu nie istnieje."

        try:

            Logger.info(
                f"Usuwanie backupu '{filename}' z serwera '{guild.name}'."
            )

            backup_path.unlink()

            await BackupRepository.delete_backup(
                guild.id,
                filename
            )

            Logger.success(
                f"Backup '{filename}' został usunięty."
            )

            return True, "Backup został pomyślnie usunięty."

        except Exception as error:

            Logger.error(
                f"Błąd podczas usuwania backupu '{filename}': {error}"
            )

            return False, "Nie udało się usunąć backupu."
