from abc import ABC


class BasePlugin(ABC):

    name = "Unnamed Plugin"

    version = "1.0.0"

    async def on_load(self, bot):
        pass

    async def backup(self, guild):
        return {}

    async def restore(self, guild, data):
        pass
