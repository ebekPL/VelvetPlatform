import discord

from discord.ext import commands
from discord import app_commands

from ui.automod.dashboard import AutoModDashboard


class AutoModDashboardCog(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="automod",
        description="Otwiera panel zarządzania AutoModem."
    )
    @app_commands.default_permissions(
        administrator=True
    )
    async def automod(
        self,
        interaction: discord.Interaction
    ):

        await interaction.response.send_message(
            embed=AutoModDashboard.embed(),
            view=AutoModDashboard.view(),
            ephemeral=True
        )


async def setup(bot):

    await bot.add_cog(
        AutoModDashboardCog(bot)
    )
