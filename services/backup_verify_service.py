import json

from services.logger_service import Logger


class BackupVerifyService:

    REQUIRED_KEYS = [
        "metadata",
        "guild",
        "roles",
        "categories",
        "channels"
    ]

    @staticmethod
    def verify(path):

        Logger.info(
            f"Weryfikacja backupu '{path.name}'..."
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
                f"Nie można odczytać backupu '{path.name}': {error}"
            )

            return (
                False,
                "Nie można odczytać pliku backupu."
            )

        for key in BackupVerifyService.REQUIRED_KEYS:

            if key not in data:

                Logger.warning(
                    f"Backup '{path.name}' nie zawiera sekcji '{key}'."
                )

                return (
                    False,
                    f"Brakuje sekcji '{key}'."
                )

        version = data.get("version")

        if version is None:

            Logger.warning(
                f"Backup '{path.name}' nie posiada wersji."
            )

            return (
                False,
                "Backup nie zawiera informacji o wersji."
            )

        Logger.success(
            f"Backup '{path.name}' przeszedł pomyślnie weryfikację."
        )

        return (
            True,
            "Backup jest poprawny."
        )
