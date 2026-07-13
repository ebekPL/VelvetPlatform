import discord

from services.search.search_service import SearchService

from ui.documentation.controller import (
    DocumentationController
)

from ui.documentation.details_view import (
    DocumentationDetailsView
)


class SearchModal(
    discord.ui.Modal,
    title="Search"
):

    query = discord.ui.TextInput(

        label="Search",

        placeholder="backup, automod, ban..."

    )

    async def on_submit(
        self,
        interaction: discord.Interaction
    ):

        results = SearchService.search(
            self.query.value
        )

        if not results:

            await interaction.response.send_message(

                "❌ Nothing found.",

                ephemeral=True

            )

            return

        first = results[0]

        if first["type"] == "module":

            await DocumentationController.show_module(

                interaction,

                first["data"]["id"],

                DocumentationDetailsView(

                    first["data"]["id"]

                )

            )

            return

        await DocumentationController.show_command(

            interaction,

            first["data"],

            DocumentationDetailsView(

                first["data"]["module"]

            )

        )


class SearchView:

    @staticmethod
    async def show(
        interaction: discord.Interaction
    ):

        await interaction.response.send_modal(
            SearchModal()
        )
