from pathlib import Path

from repositories.backup_repository import BackupRepository


class LatestBackupService:

    @staticmethod
    async def get(
        guild_id: int
    ):

        backup = await BackupRepository.get_latest_backup(
            guild_id
        )

        if backup is None:
            return None

        return (
            Path("backups")
            / str(guild_id)
            / backup["filename"]
        )
