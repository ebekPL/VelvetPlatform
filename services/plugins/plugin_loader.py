import os
import importlib

from services.plugins.plugin_registry import PluginRegistry

from registry.module_registry import ModuleRegistry
from registry.command_registry import CommandRegistry


class PluginLoader:

    @staticmethod
    async def load():

        root = "plugins"

        if not os.path.isdir(root):
            return

        for folder in os.listdir(root):

            path = os.path.join(
                root,
                folder
            )

            if not os.path.isdir(path):
                continue

            try:

                module = importlib.import_module(
                    f"plugins.{folder}.plugin"
                )

                plugin = module.Plugin()

                await plugin.load()

                PluginRegistry.register(
                    plugin
                )

                if plugin.module:

                    ModuleRegistry.register(
                        plugin.module
                    )

                for command in plugin.commands:

                    CommandRegistry.register(
                        command
                    )

                print(
                    f"[PluginLoader] Loaded {plugin.name}"
                )

            except Exception as e:

                print(
                    f"[PluginLoader] {folder}: {e}"
                )
