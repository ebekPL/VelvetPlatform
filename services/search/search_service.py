from registry.command_registry import CommandRegistry
from registry.module_registry import ModuleRegistry


class SearchService:

    @staticmethod
    def search(query: str):

        query = query.lower().strip()

        results = []

        for module in ModuleRegistry.all():

            if (
                query in module["name"].lower()
                or query in module["description"].lower()
            ):

                results.append({
                    "type": "module",
                    "data": module
                })

        for command in CommandRegistry.all():

            if (
                query in command["name"].lower()
                or query in command["description"].lower()
            ):

                results.append({
                    "type": "command",
                    "data": command
                })

        return results
