import discord

from discord.ext import commands
from discord import app_commands

from registry.command_registry import CommandRegistry
from services.plugins.plugin_registry import PluginRegistry

from ui.dashboard.dashboard_view import DashboardView


class Velvet(commands.Cog):

    VERSION = "2.0 Beta"

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="velvet",
        description="Otwiera panel Velvet Manager."
    )
    async def velvet(
        self,
        interaction: discord.Interaction
    ):

        guilds = len(self.bot.guilds)
        commands_count = len(CommandRegistry.all())
        plugins = len(PluginRegistry.all())

        embed = discord.Embed(
            title="🌌 Velvet Manager",
            description=(
                "## Centrum zarządzania serwerem\n\n"
                "Wybierz moduł, którym chcesz zarządzać."
            ),
            color=0x5865F2
        )

        embed.add_field(
            name="📦 Załadowane moduły",
            value=str(plugins),
            inline=True
        )

        embed.add_field(
            name="⌨️ Komendy",
            value=str(commands_count),
            inline=True
        )

        embed.add_field(
            name="🌍 Serwery",
            value=str(guilds),
            inline=True
        )

        embed.add_field(
            name="📌 Wersja",
            value=self.VERSION,
            inline=True
        )

        embed.add_field(
            name="⚡ Status",
            value="🟢 Online",
            inline=True
        )

        embed.add_field(
            name="🧩 Architektura",
            value="Plugin System v2",
            inline=True
        )

        embed.set_footer(
            text="Velvet Manager • Dashboard v2"
        )

        await interaction.response.send_message(
            embed=embed,
            view=DashboardView(),
            ephemeral=True
        )


async def setup(bot):
    await bot.add_cog(
        Velvet(bot)
    )
