import discord

from ui.core.base_view import BaseView
from registry.command_registry import CommandRegistry
from ui.documentation.controller import DocumentationController


class CommandView(BaseView):

    def __init__(self, module_id: str):

        super().__init__(timeout=300)

        self.add_item(
            CommandSelect(module_id)
        )


class CommandSelect(discord.ui.Select):

    def __init__(self, module_id: str):

        self.module_id = module_id

        options = []

        for command in CommandRegistry.module(module_id):

            options.append(
                discord.SelectOption(
                    label=command["name"],
                    description=command["description"][:100]
                )
            )

        super().__init__(
            placeholder="📋 Wybierz komendę...",
            options=options
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        command = None

        for item in CommandRegistry.module(
            self.module_id
        ):

            if item["name"] == self.values[0]:

                command = item
                break

        if command is None:

            await interaction.response.send_message(
                "❌ Nie znaleziono komendy.",
                ephemeral=True
            )

            return

        from ui.documentation.details_view import (
            DocumentationDetailsView
        )

        await DocumentationController.show_command(
            interaction,
            command,
            DocumentationDetailsView(
                self.module_id
            )
        )
