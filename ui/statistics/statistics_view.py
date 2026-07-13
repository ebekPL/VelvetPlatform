from ui.dashboard.plugin_controller import PluginController


class StatisticsView:

    @classmethod
    async def show(
        cls,
        interaction,
        plugin
    ):

        await PluginController.statistics(
            interaction,
            plugin
        )
