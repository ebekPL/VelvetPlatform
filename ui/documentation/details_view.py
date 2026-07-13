import discord

from ui.core.base_view import BaseView

from ui.documentation.command_view import (
    CommandView
)


class DocumentationDetailsView(BaseView):

    def __init__(
        self,
        module_id: str
    ):

        super().__init__(
            timeout=300
        )

        self.module_id = module_id

        self.add_item(
            BackButton(
                module_id
            )
        )


class BackButton(discord.ui.Button):

    def __init__(
        self,
        module_id: str
    ):

        super().__init__(

            label="◀ Powrót",

            style=discord.ButtonStyle.secondary

        )

        self.module_id = module_id

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await interaction.response.edit_message(

            view=CommandView(
                self.module_id
            )

        )
