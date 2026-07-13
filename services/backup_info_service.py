import json
from pathlib import Path

from services.logger_service import Logger


class BackupInfoService:

    @staticmethod
    def get_info(
        path: Path
    ):

        Logger.info(
            f"Odczytywanie informacji o backupie '{path.name}'."
        )

        try:

            with open(
                path,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

        except Exception as error:

            Logger.error(
                f"Nie udało się odczytać backupu '{path.name}': {error}"
            )

            raise

        metadata = data.get("metadata", {})

        info = {
            "guild": metadata.get(
                "guild_name",
                "Nieznany"
            ),
            "author": metadata.get(
                "author_name",
                "Nieznany"
            ),
            "created_at": metadata.get(
                "created_at",
                "Brak"
            ),
            "version": data.get(
                "version",
                "Brak"
            ),
            "roles": len(
                data.get("roles", [])
            ),
            "categories": len(
                data.get("categories", [])
            ),
            "channels": len(
                data.get("channels", [])
            ),
            "emojis": len(
                data.get("emojis", [])
            ),
            "stickers": len(
                data.get("stickers", [])
            )
        }

        Logger.success(
            f"Pobrano informacje o backupie '{path.name}'."
        )

        return info
