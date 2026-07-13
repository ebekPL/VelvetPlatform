import discord

from ui.automod.dashboard import AutoModDashboard


class AutoModController:

    @staticmethod
    async def show_dashboard(
        interaction: discord.Interaction
    ):

        await interaction.response.edit_message(
            embed=AutoModDashboard.embed(),
            view=AutoModDashboard.view()
        )
