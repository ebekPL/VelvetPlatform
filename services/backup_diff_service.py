import json


class BackupDiffService:

    @staticmethod
    def load(path):

        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def diff(old_path, new_path):

        old = BackupDiffService.load(old_path)
        new = BackupDiffService.load(new_path)

        result = {}

        for key in [
            "roles",
            "categories",
            "channels",
            "emojis",
            "stickers"
        ]:

            old_names = {
                item["name"]
                for item in old.get(key, [])
            }

            new_names = {
                item["name"]
                for item in new.get(key, [])
            }

            result[key] = {

                "added": sorted(
                    list(new_names - old_names)
                ),

                "removed": sorted(
                    list(old_names - new_names)
                )

            }

        return result
