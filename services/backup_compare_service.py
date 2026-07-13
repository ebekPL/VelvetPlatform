from services.logger_service import Logger
from services.backup_reader_service import BackupReaderService


class BackupCompareService:

    @staticmethod
    def _names(items):

        return {
            item.get("name")
            for item in items
            if item.get("name")
        }

    @staticmethod
    def compare(
        first_path,
        second_path
    ):

        Logger.info(
            f"Porównywanie backupów '{first_path.name}' i '{second_path.name}'."
        )

        first = BackupReaderService.read(first_path)
        second = BackupReaderService.read(second_path)

        first_roles = BackupCompareService._names(first.get("roles", []))
        second_roles = BackupCompareService._names(second.get("roles", []))

        first_categories = BackupCompareService._names(first.get("categories", []))
        second_categories = BackupCompareService._names(second.get("categories", []))

        first_channels = BackupCompareService._names(first.get("channels", []))
        second_channels = BackupCompareService._names(second.get("channels", []))

        first_emojis = BackupCompareService._names(first.get("emojis", []))
        second_emojis = BackupCompareService._names(second.get("emojis", []))

        first_stickers = BackupCompareService._names(first.get("stickers", []))
        second_stickers = BackupCompareService._names(second.get("stickers", []))

        result = {
            "roles_added": sorted(second_roles - first_roles),
            "roles_removed": sorted(first_roles - second_roles),

            "categories_added": sorted(second_categories - first_categories),
            "categories_removed": sorted(first_categories - second_categories),

            "channels_added": sorted(second_channels - first_channels),
            "channels_removed": sorted(first_channels - second_channels),

            "emojis_added": sorted(second_emojis - first_emojis),
            "emojis_removed": sorted(first_emojis - second_emojis),

            "stickers_added": sorted(second_stickers - first_stickers),
            "stickers_removed": sorted(first_stickers - second_stickers),
        }

        Logger.success("Porównanie backupów zakończone.")

        return result
