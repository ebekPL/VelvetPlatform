from services.plugins.plugin_registry import PluginRegistry
from services.statistics.statistics_manager import StatisticsManager


class StatisticsService:

    @classmethod
    async def plugin(
        cls,
        plugin_id: str
    ):

        plugin = PluginRegistry.get(plugin_id)

        if plugin is None:
            return {}

        #
        # Dynamic statistics
        #

        stats = StatisticsManager.plugin(
            plugin_id
        )

        #
        # Plugin custom statistics
        #

        method = getattr(
            plugin,
            "get_statistics",
            None
        )

        if callable(method):

            custom = await method()

            if custom:

                stats.update(
                    custom
                )

        return stats

    @classmethod
    async def all(cls):

        result = {}

        for plugin in PluginRegistry.all():

            result[plugin.id] = await cls.plugin(
                plugin.id
            )

        return result
