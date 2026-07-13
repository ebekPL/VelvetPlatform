from pathlib import Path

from services.logger_service import Logger


class BackupListService:

    @staticmethod
    def get_backups(
        guild_id: int
    ) -> list[str]:

        folder = Path("backups") / str(guild_id)

        if not folder.exists():
            return []

        backups = sorted(
            (
                file.name
                for file in folder.iterdir()
                if file.is_file() and file.suffix == ".velvet"
            ),
            reverse=True
        )

        Logger.info(
            f"Znaleziono {len(backups)} backupów dla serwera {guild_id}."
        )

        return backups
