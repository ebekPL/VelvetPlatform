import discord

from ui.core.navigator import Navigator


class ViewManager:

    @staticmethod
    async def show(
        interaction: discord.Interaction,
        *,
        embed: discord.Embed,
        view: discord.ui.View
    ):

        Navigator.push(
            interaction.user.id,
            embed,
            view
        )

        if interaction.response.is_done():

            await interaction.edit_original_response(
                content=None,
                embed=embed,
                view=view
            )

        else:

            await interaction.response.edit_message(
                content=None,
                embed=embed,
                view=view
            )

    @staticmethod
    async def back(
        interaction: discord.Interaction
    ):

        screen = Navigator.back(
            interaction.user.id
        )

        if screen is None:
            return

        embed, view = screen

        if interaction.response.is_done():

            await interaction.edit_original_response(
                content=None,
                embed=embed,
                view=view
            )

        else:

            await interaction.response.edit_message(
                content=None,
                embed=embed,
                view=view
            )

    @staticmethod
    async def close(
        interaction: discord.Interaction
    ):

        Navigator.clear(
            interaction.user.id
        )

        if interaction.response.is_done():

            await interaction.edit_original_response(
                content="✅ Panel został zamknięty.",
                embed=None,
                view=None
            )

        else:

            await interaction.response.edit_message(
                content="✅ Panel został zamknięty.",
                embed=None,
                view=None
            )
