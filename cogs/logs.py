import discord

from discord.ext import commands
from discord import app_commands

from ui.logs.main_view import LogsMainView


class Logs(commands.Cog):

    def __init__(
        self,
        bot
    ):

        self.bot = bot

    @app_commands.command(
        name="logs",
        description="Otwiera panel konfiguracji logów."
    )
    @app_commands.default_permissions(
        administrator=True
    )
    async def logs(
        self,
        interaction: discord.Interaction
    ):

        await LogsMainView.show(
            interaction
        )


async def setup(bot):

    await bot.add_cog(
        Logs(bot)
    )
