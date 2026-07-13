from services.plugins.plugin_registry import PluginRegistry


class SettingsRegistry:

    @staticmethod
    def all():

        settings = {}

        for plugin in PluginRegistry.all():

            plugin_settings = getattr(
                plugin,
                "settings",
                []
            )

            if plugin_settings:

                settings[plugin.id] = plugin_settings

        return settings

    @staticmethod
    def plugin(plugin_id: str):

        plugin = PluginRegistry.get(plugin_id)

        if plugin is None:
            return []

        return getattr(
            plugin,
            "settings",
            []
        )
