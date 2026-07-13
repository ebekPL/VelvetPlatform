from registry.command_registry import CommandRegistry


class DocumentationService:

    @staticmethod
    def modules():

        modules = []

        for command in CommandRegistry.all():

            if command["module"] not in modules:
                modules.append(
                    command["module"]
                )

        return sorted(modules)

    @staticmethod
    def commands(
        module: str
    ):

        return CommandRegistry.module(
            module
        )

    @staticmethod
    def command(
        name: str
    ):

        for command in CommandRegistry.all():

            if command["name"] == name:
                return command

        return None

    @staticmethod
    def search(
        query: str
    ):

        query = query.lower()

        return [

            command

            for command in CommandRegistry.all()

            if (
                query in command["name"].lower()
                or query in command["description"].lower()
            )

        ]
