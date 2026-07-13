import discord

from discord.ext import commands
from discord import app_commands

from services.colors import SUCCESS, ERROR
from services.embed_service import EmbedService
from services.automod.config_service import AutoModConfigService


MODULES = [

    "spam",

    "flood",

    "duplicate",

    "links",

    "invites",

    "mentions",

    "caps",

    "emojis",

    "attachments",

    "profanity",

    "scam"

]


class AutoModModule(commands.Cog):

    def __init__(self, bot):

        self.bot = bot

    @app_commands.command(
        name="automod_module",
        description="Włącza lub wyłącza moduł AutoModa."
    )
    @app_commands.default_permissions(
        administrator=True
    )
    async def automod_module(

        self,

        interaction: discord.Interaction,

        module: str,

        enabled: bool

    ):

        module = module.lower()

        if module not in MODULES:

            embed = EmbedService.create(
                "❌ Nieznany moduł",
                ERROR
            )

            return await interaction.response.send_message(
                embed=embed,
                ephemeral=True
            )

        AutoModConfigService.set_enabled(
            interaction.guild.id,
            module,
            enabled
        )

        embed = EmbedService.create(
            "✅ Zapisano",
            SUCCESS
        )

        embed.description = (

            f"Moduł **{module}** został "

            f"{'włączony' if enabled else 'wyłączony'}."

        )

        await interaction.response.send_message(

            embed=embed,

            ephemeral=True

        )


async def setup(bot):

    await bot.add_cog(
        AutoModModule(bot)
    )
