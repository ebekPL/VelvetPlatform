import json
from pathlib import Path


class AutoModStatisticsService:

    BASE = Path("database/stats")

    @classmethod
    def _path(cls, guild_id: int):

        cls.BASE.mkdir(
            parents=True,
            exist_ok=True
        )

        return cls.BASE / f"{guild_id}.json"

    @classmethod
    def load(cls, guild_id: int):

        path = cls._path(guild_id)

        if not path.exists():

            cls.save(guild_id, {})

        with open(
            path,
            "r",
            encoding="utf8"
        ) as f:

            return json.load(f)

    @classmethod
    def save(
        cls,
        guild_id: int,
        data: dict
    ):

        with open(
            cls._path(guild_id),
            "w",
            encoding="utf8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )

    @classmethod
    def increment(
        cls,
        guild_id: int,
        detector: str
    ):

        data = cls.load(guild_id)

        data[detector] = data.get(detector, 0) + 1

        cls.save(
            guild_id,
            data
        )

    @classmethod
    def reset(
        cls,
        guild_id: int
    ):

        cls.save(
            guild_id,
            {}
        )
