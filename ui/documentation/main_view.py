import discord

from registry.module_registry import ModuleRegistry

from ui.core.base_view import BaseView
from ui.documentation.controller import DocumentationController


class DocumentationView(BaseView):

    def __init__(self):

        super().__init__(timeout=300)

        self.add_item(ModuleSelect())


class ModuleSelect(discord.ui.Select):

    def __init__(self):

        options = []

        for module in ModuleRegistry.all():

            if module["id"] == "documentation":
                continue

            options.append(

                discord.SelectOption(

                    label=module["name"],

                    value=module["id"],

                    emoji=module["emoji"],

                    description=module["description"]

                )

            )

        super().__init__(

            placeholder="📚 Wybierz moduł...",

            options=options

        )

    async def callback(

        self,

        interaction: discord.Interaction

    ):

        await DocumentationController.show_module(

            interaction,

            self.values[0],

            DocumentationView()

        )
