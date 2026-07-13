import json
from pathlib import Path


DEFAULT_CONFIG = {
    "enabled": False,
    "channel": None,
    "events": {
        "moderation": True,
        "messages": True,
        "members": True,
        "channels": True,
        "roles": True,
        "voice": True,
        "emojis": True,
        "backup": True,
        "automod": True,
        "antinuke": True,
        "system": True
    }
}


class LogsConfigService:

    ROOT = Path("database/logs")

    @classmethod
    def get_path(
        cls,
        guild_id: int
    ):

        cls.ROOT.mkdir(
            parents=True,
            exist_ok=True
        )

        return cls.ROOT / f"{guild_id}.json"

    @classmethod
    def load(
        cls,
        guild_id: int
    ):

        path = cls.get_path(guild_id)

        if not path.exists():
            cls.save(
                guild_id,
                DEFAULT_CONFIG.copy()
            )

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:
            data = json.load(f)

        data.setdefault("events", {})

        for key, value in DEFAULT_CONFIG["events"].items():
            data["events"].setdefault(
                key,
                value
            )

        return data

    @classmethod
    def save(
        cls,
        guild_id: int,
        data: dict
    ):

        with open(
            cls.get_path(guild_id),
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
    def enable(
        cls,
        guild_id: int
    ):

        data = cls.load(guild_id)
        data["enabled"] = True
        cls.save(guild_id, data)

    @classmethod
    def disable(
        cls,
        guild_id: int
    ):

        data = cls.load(guild_id)
        data["enabled"] = False
        cls.save(guild_id, data)

    @classmethod
    def set_channel(
        cls,
        guild_id: int,
        channel_id: int
    ):

        data = cls.load(guild_id)
        data["channel"] = channel_id
        cls.save(guild_id, data)

    @classmethod
    def toggle_event(
        cls,
        guild_id: int,
        event: str
    ):

        data = cls.load(guild_id)

        current = data["events"].get(
            event,
            True
        )

        data["events"][event] = not current

        cls.save(
            guild_id,
            data
        )

    @classmethod
    def event_enabled(
        cls,
        guild_id: int,
        event: str
    ):

        data = cls.load(guild_id)

        return (
            data["enabled"]
            and data["events"].get(
                event,
                True
            )
        )
