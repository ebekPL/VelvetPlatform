from collections import defaultdict


class StatisticsManager:

    _stats = defaultdict(lambda: defaultdict(int))

    @classmethod
    def increment(
        cls,
        plugin: str,
        key: str,
        amount: int = 1
    ):

        cls._stats[plugin][key] += amount

    @classmethod
    def decrement(
        cls,
        plugin: str,
        key: str,
        amount: int = 1
    ):

        cls._stats[plugin][key] -= amount

    @classmethod
    def set(
        cls,
        plugin: str,
        key: str,
        value
    ):

        cls._stats[plugin][key] = value

    @classmethod
    def get(
        cls,
        plugin: str,
        key: str,
        default=0
    ):

        return cls._stats[plugin].get(
            key,
            default
        )

    @classmethod
    def plugin(
        cls,
        plugin: str
    ):

        return dict(
            cls._stats[plugin]
        )

    @classmethod
    def all(cls):

        return {

            plugin: dict(values)

            for plugin, values

            in cls._stats.items()

        }

    @classmethod
    def clear_plugin(
        cls,
        plugin: str
    ):

        cls._stats.pop(
            plugin,
            None
        )

    @classmethod
    def clear(cls):

        cls._stats.clear()
