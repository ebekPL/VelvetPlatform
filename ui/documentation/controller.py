import discord

from services.documentation.module_documentation_service import (
    ModuleDocumentationService
)

from services.documentation.embed_builder import (
    DocumentationEmbedBuilder
)

from ui.core.view_manager import ViewManager


class DocumentationController:

    @staticmethod
    async def show_module(
        interaction: discord.Interaction,
        module_id: str,
        view: discord.ui.View
    ):

        data = ModuleDocumentationService.build(
            module_id
        )

        if data is None:

            await interaction.response.send_message(
                "❌ Nie znaleziono modułu.",
                ephemeral=True
            )

            return

        embed = DocumentationEmbedBuilder.module(
            data
        )

        await ViewManager.show(
            interaction,
            embed=embed,
            view=view
        )

    @staticmethod
    async def show_command(
        interaction: discord.Interaction,
        command: dict,
        view: discord.ui.View
    ):

        embed = DocumentationEmbedBuilder.command(
            command
        )

        await ViewManager.show(
            interaction,
            embed=embed,
            view=view
        )
