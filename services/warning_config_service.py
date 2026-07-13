import json

from pathlib import Path


class WarningConfigService:

    BASE = Path("database/config/warnings")

    DEFAULT = {
        "enabled": True,
        "thresholds": {
            "3": {
                "action": "timeout",
                "duration": 30
            },
            "5": {
                "action": "timeout",
                "duration": 1440
            },
            "7": {
                "action": "ban"
            }
        }
    }

    @classmethod
    def get_path(
        cls,
        guild_id: int
    ):

        cls.BASE.mkdir(
            parents=True,
            exist_ok=True
        )

        return cls.BASE / f"{guild_id}.json"

    @classmethod
    def load(
        cls,
        guild_id: int
    ):

        path = cls.get_path(guild_id)

        if not path.exists():

            cls.save(
                guild_id,
                cls.DEFAULT
            )

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    @classmethod
    def save(
        cls,
        guild_id: int,
        data: dict
    ):

        path = cls.get_path(guild_id)

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )

