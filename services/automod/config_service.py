import json
from pathlib import Path


class AutoModConfigService:

    BASE = Path("database/config/automod")

    DEFAULT = {
        "enabled": True,

        "spam": {
            "enabled": True,
            "limit": 5,
            "window": 5,
            "action": "delete"
        },

        "flood": {
            "enabled": True,
            "limit": 5,
            "window": 5,
            "action": "delete"
        },

        "duplicate": {
            "enabled": True,
            "limit": 3,
            "window": 10,
            "action": "delete"
        },

        "links": {
            "enabled": False,
            "action": "delete"
        },

        "invites": {
            "enabled": True,
            "action": "delete"
        },

        "mentions": {
            "enabled": True,
            "limit": 5,
            "action": "warn"
        },

        "caps": {
            "enabled": False,
            "percent": 70,
            "action": "delete"
        },

        "emojis": {
            "enabled": False,
            "limit": 10,
            "action": "delete"
        },

        "attachments": {
            "enabled": False,
            "action": "delete"
        },

        "profanity": {
            "enabled": False,
            "action": "warn"
        },

        "scam": {
            "enabled": True,
            "action": "ban"
        }
    }

    @classmethod
    def load(cls, guild_id: int):

        cls.BASE.mkdir(
            parents=True,
            exist_ok=True
        )

        path = cls.BASE / f"{guild_id}.json"

        if not path.exists():

            with open(path, "w", encoding="utf8") as f:
                json.dump(
                    cls.DEFAULT,
                    f,
                    indent=4,
                    ensure_ascii=False
                )

        with open(path, "r", encoding="utf8") as f:
            return json.load(f)

    @classmethod
    def save(
        cls,
        guild_id: int,
        data: dict
    ):

        path = cls.BASE / f"{guild_id}.json"

        with open(path, "w", encoding="utf8") as f:
            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )

    @classmethod
    def get_module(
        cls,
        guild_id: int,
        module: str
    ):

        data = cls.load(guild_id)

        return data.get(module)

    @classmethod
    def set_module(
        cls,
        guild_id: int,
        module: str,
        value: dict
    ):

        data = cls.load(guild_id)

        data[module] = value

        cls.save(
            guild_id,
            data
        )

    @classmethod
    def set_enabled(
        cls,
        guild_id: int,
        module: str,
        enabled: bool
    ):

        data = cls.load(guild_id)

        if module not in data:
            return False

        if not isinstance(data[module], dict):
            return False

        data[module]["enabled"] = enabled

        cls.save(
            guild_id,
            data
        )

        return True

    @classmethod
    def set_action(
        cls,
        guild_id: int,
        module: str,
        action: str
    ):

        data = cls.load(guild_id)

        if module not in data:
            return False

        if not isinstance(data[module], dict):
            return False

        data[module]["action"] = action

        cls.save(
            guild_id,
            data
        )

        return True
