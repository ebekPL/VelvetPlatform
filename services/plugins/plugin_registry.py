class PluginRegistry:

    _plugins = {}

    @classmethod
    def register(
        cls,
        plugin
    ):

        cls._plugins[
            plugin.id
        ] = plugin

    @classmethod
    def get(
        cls,
        plugin_id: str
    ):

        return cls._plugins.get(
            plugin_id
        )

    @classmethod
    def all(cls):

        return list(
            cls._plugins.values()
        )

    @classmethod
    def with_capability(
        cls,
        capability: str
    ):

        return [

            plugin

            for plugin in cls.all()

            if plugin.capabilities.get(
                capability,
                False
            )

        ]
