import json
from pathlib import Path


class ConfigService:

    ROOT = Path("data/config")

    _cache = {}

    @classmethod
    def _path(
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

        if guild_id in cls._cache:

            return cls._cache[guild_id]

        path = cls._path(
            guild_id
        )

        if not path.exists():

            cls._cache[guild_id] = {}

            return cls._cache[guild_id]

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            cls._cache[guild_id] = json.load(f)

        return cls._cache[guild_id]

    @classmethod
    def save(
        cls,
        guild_id: int,
        data: dict
    ):

        cls._cache[guild_id] = data

        path = cls._path(
            guild_id
        )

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
    def get(
        cls,
        guild_id: int,
        plugin: str,
        key: str,
        default=None
    ):

        data = cls.load(
            guild_id
        )

        return (
            data
            .get(plugin, {})
            .get(key, default)
        )

    @classmethod
    def set(
        cls,
        guild_id: int,
        plugin: str,
        key: str,
        value
    ):

        data = cls.load(
            guild_id
        )

        data.setdefault(
            plugin,
            {}
        )[key] = value

        cls.save(
            guild_id,
            data
        )

    @classmethod
    def plugin(
        cls,
        guild_id: int,
        plugin: str
    ):

        return cls.load(
            guild_id
        ).get(
            plugin,
            {}
        )

    @classmethod
    def reload(
        cls,
        guild_id: int
    ):

        cls._cache.pop(
            guild_id,
            None
        )

        return cls.load(
            guild_id
        )

    @classmethod
    def clear_cache(cls):

        cls._cache.clear()
