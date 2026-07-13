from services.logger_service import Logger
from services.plugins.plugin_loader import PluginLoader

from core.kernel.context import KernelContext


class VelvetKernel:

    _context = KernelContext()

    @classmethod
    async def boot(cls):

        Logger.info(
            "Booting Velvet Kernel..."
        )

        await PluginLoader.load()

        Logger.success(
            "Velvet Kernel ready."
        )

    @classmethod
    def context(cls):

        return cls._context
