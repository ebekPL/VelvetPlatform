from registry.module_docs import ModuleDocs
from registry.command_registry import CommandRegistry


class ModuleDocumentationService:

    @staticmethod
    def build(module_id: str):

        module = ModuleDocs.get(module_id)

        if module is None:
            return None

        commands = CommandRegistry.module(module_id)

        return {
            "title": module["title"],
            "description": module["description"],
            "features": module["features"],
            "commands": commands
        }

    @staticmethod
    def command_count(module_id: str):

        return len(
            CommandRegistry.module(module_id)
        )

    @staticmethod
    def total_commands():

        return len(
            CommandRegistry.all()
        )
