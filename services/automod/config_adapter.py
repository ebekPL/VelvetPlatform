from services.config.config_service import ConfigService
from services.plugins.plugin_registry import PluginRegistry


class AutoModConfigAdapter:

    PLUGIN_ID = "automod"

    @classmethod
    def get(
        cls,
        guild_id: int,
        key: str
    ):

        plugin = PluginRegistry.get(
            cls.PLUGIN_ID
        )

        if plugin is None:
            return None

        for setting in plugin.settings:

            if setting.id != key:
                continue

            return ConfigService.get(
                guild_id,
                cls.PLUGIN_ID,
                key,
                setting.default
            )

        return None

    @classmethod
    def enabled(
        cls,
        guild_id: int
    ):

        return cls.get(
            guild_id,
            "enabled"
        )

    @classmethod
    def section(
        cls,
        guild_id: int,
        detector: str
    ):

        data = {}

        prefix = detector + "_"

        plugin = PluginRegistry.get(
            cls.PLUGIN_ID
        )

        if plugin is None:
            return data

        for setting in plugin.settings:

            if not setting.id.startswith(prefix):
                continue

            name = setting.id[len(prefix):]

            data[name] = cls.get(
                guild_id,
                setting.id
            )

        return data
