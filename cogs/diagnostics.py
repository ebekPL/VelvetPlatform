import platform

import discord
from discord.ext import commands
from discord import app_commands

from core.version import VERSION, BUILD, BOT_NAME
from services.embed_service import EmbedService
from services.colors import INFO


class Diagnostics(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="diagnostics",
        description="Wyświetla informacje diagnostyczne bota."
    )
    @app_commands.default_permissions(
        administrator=True
    )
    async def diagnostics(
        self,
        interaction: discord.Interaction
    ):

        embed = EmbedService.create(
            "🩺 Velvet Diagnostics",
            INFO
        )

        embed.add_field(
            name="🤖 Bot",
            value="🟢 Online",
            inline=True
        )

        embed.add_field(
            name="📦 Wersja",
            value=f"{VERSION}\nBuild: {BUILD}",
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
            name="🆔 ID Bota",
            value=str(self.bot.user.id),
            inline=False
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )


async def setup(bot):
    await bot.add_cog(
        Diagnostics(bot)
    )
