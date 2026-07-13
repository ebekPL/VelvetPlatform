import json
from pathlib import Path


class AntiNukeConfigService:

    DEFAULT_CONFIG = {
        "enabled": False,
        "punishment": "ban",

        "channel_delete_limit": 3,
        "channel_create_limit": 5,

        "role_delete_limit": 3,
        "role_create_limit": 5,

        "ban_limit": 3,
        "webhook_limit": 2,

        "whitelist": []
    }

    @staticmethod
    def get_path(guild_id: int):

        return (
            Path("database")
            / "antinuke"
            / f"{guild_id}.json"
        )

    @classmethod
    def load(
        cls,
        guild_id: int
    ):

        path = cls.get_path(guild_id)

        if not path.exists():

            cls.save(
                guild_id,
                cls.DEFAULT_CONFIG.copy()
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

    @classmethod
    def set_enabled(
        cls,
        guild_id: int,
        value: bool
    ):

        data = cls.load(guild_id)

        data["enabled"] = value

        cls.save(
            guild_id,
            data
        )

    @classmethod
    def set_punishment(
        cls,
        guild_id: int,
        punishment: str
    ):

        data = cls.load(guild_id)

        data["punishment"] = punishment

        cls.save(
            guild_id,
            data
        )

    @classmethod
    def set_limit(
        cls,
        guild_id: int,
        key: str,
        value: int
    ):

        data = cls.load(guild_id)

        data[key] = value

        cls.save(
            guild_id,
            data
        )

    @classmethod
    def add_whitelist(
        cls,
        guild_id: int,
        user_id: int
    ):

        data = cls.load(guild_id)

        if user_id not in data["whitelist"]:
            data["whitelist"].append(user_id)

        cls.save(
            guild_id,
            data
        )

    @classmethod
    def remove_whitelist(
        cls,
        guild_id: int,
        user_id: int
    ):

        data = cls.load(guild_id)

        if user_id in data["whitelist"]:
            data["whitelist"].remove(user_id)

        cls.save(
            guild_id,
            data
        )

    @classmethod
    def get_whitelist(
        cls,
        guild_id: int
    ):

        data = cls.load(guild_id)

        return data["whitelist"]

