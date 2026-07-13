import platform

import discord
from discord.ext import commands
from discord import app_commands

from core.version import (
    BOT_NAME,
    VERSION,
    BUILD,
    AUTHOR
)

from services.embed_service import EmbedService
from services.colors import INFO


class Info(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="info",
        description="Informacje o Velvet Manager."
    )
    async def info(
        self,
        interaction: discord.Interaction
    ):

        embed = EmbedService.create(
            f"✨ {BOT_NAME}",
            INFO
        )

        embed.description = (
            "Nowoczesny bot administracyjny "
            "stworzony z myślą o bezpieczeństwie "
            "i zarządzaniu serwerami Discord."
        )

        embed.add_field(
            name="📦 Wersja",
            value=VERSION,
            inline=True
        )

        embed.add_field(
            name="🏗 Build",
            value=BUILD,
            inline=True
        )

        embed.add_field(
            name="👨‍💻 Autor",
            value=AUTHOR,
            inline=True
        )

        embed.add_field(
            name="🐍 Python",
            value=platform.python_version(),
            inline=True
        )

        embed.add_field(
            name="📚 discord.py",
            value=discord.__version__,
            inline=True
        )

        embed.add_field(
            name="🏠 Serwery",
            value=str(len(self.bot.guilds)),
            inline=True
        )

        embed.add_field(
            name="🧩 Cogi",
            value=str(len(self.bot.cogs)),
            inline=True
        )

        embed.add_field(
            name="⌨️ Komendy",
            value=str(len(self.bot.tree.get_commands())),
            inline=True
        )

        embed.add_field(
            name="🏓 Ping",
            value=f"{round(self.bot.latency * 1000)} ms",
            inline=True
        )

        embed.set_thumbnail(
            url=self.bot.user.display_avatar.url
        )

        await interaction.response.send_message(
            embed=embed
        )


async def setup(bot):

    await bot.add_cog(
        Info(bot)
    )
