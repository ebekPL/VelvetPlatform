from services.plugins.plugin_registry import PluginRegistry
from services.config.config_service import ConfigService


class AutoModSettingsSync:

    PLUGIN_ID = "automod"

    @classmethod
    def migrate(
        cls,
        guild_id: int,
        legacy_config: dict
    ):

        plugin = PluginRegistry.get(
            cls.PLUGIN_ID
        )

        if plugin is None:
            return

        #
        # Global
        #

        ConfigService.set(
            guild_id,
            cls.PLUGIN_ID,
            "enabled",
            legacy_config.get(
                "enabled",
                True
            )
        )

        #
        # Detectors
        #

        for detector, values in legacy_config.items():

            if not isinstance(
                values,
                dict
            ):
                continue

            for key, value in values.items():

                ConfigService.set(

                    guild_id,

                    cls.PLUGIN_ID,

                    f"{detector}_{key}",

                    value

                )

    @classmethod
    def defaults(
        cls,
        guild_id: int
    ):

        plugin = PluginRegistry.get(
            cls.PLUGIN_ID
        )

        if plugin is None:
            return

        for setting in plugin.settings:

            current = ConfigService.get(

                guild_id,

                cls.PLUGIN_ID,

                setting.id,

                None

            )

            if current is None:

                ConfigService.set(

                    guild_id,

                    cls.PLUGIN_ID,

                    setting.id,

                    setting.default

                )
