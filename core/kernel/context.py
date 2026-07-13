from services.plugins.plugin_registry import PluginRegistry
from registry.module_registry import ModuleRegistry
from registry.command_registry import CommandRegistry

from services.search.search_service import SearchService
from services.documentation.documentation_service import DocumentationService
from services.events.event_bus import EventBus


class KernelContext:

    @staticmethod
    def plugins():
        return PluginRegistry

    @staticmethod
    def modules():
        return ModuleRegistry

    @staticmethod
    def commands():
        return CommandRegistry

    @staticmethod
    def search():
        return SearchService

    @staticmethod
    def docs():
        return DocumentationService

    @staticmethod
    def events():
        return EventBus
