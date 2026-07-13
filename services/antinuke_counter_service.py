import time


class AntiNukeCounterService:

    counters = {}

    @classmethod
    def add(
        cls,
        guild_id: int,
        user_id: int,
        action: str
    ):

        now = time.time()

        key = (
            guild_id,
            user_id,
            action
        )

        timestamps = cls.counters.get(
            key,
            []
        )

        timestamps = [
            ts
            for ts in timestamps
            if now - ts < 10
        ]

        timestamps.append(now)

        cls.counters[key] = timestamps

        return len(timestamps)
