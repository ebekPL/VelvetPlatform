import discord

from discord.ext import commands
from discord import app_commands

from services.embed_service import EmbedService
from services.colors import SUCCESS, ERROR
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

ACTIONS = [
    "delete",
    "warn",
    "timeout",
    "kick",
    "ban"
]


class AutoModAction(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="automod_action",
        description="Ustawia akcję AutoModa."
    )
    @app_commands.default_permissions(
        administrator=True
    )
    async def automod_action(
        self,
        interaction: discord.Interaction,
        module: str,
        action: str
    ):

        module = module.lower()
        action = action.lower()

        if module not in MODULES:

            embed = EmbedService.create(
                "❌ Nieznany moduł",
                ERROR
            )

            return await interaction.response.send_message(
                embed=embed,
                ephemeral=True
            )

        if action not in ACTIONS:

            embed = EmbedService.create(
                "❌ Nieznana akcja",
                ERROR
            )

            return await interaction.response.send_message(
                embed=embed,
                ephemeral=True
            )

        AutoModConfigService.set_action(
            interaction.guild.id,
            module,
            action
        )

        embed = EmbedService.create(
            "✅ Zapisano",
            SUCCESS
        )

        embed.description = (
            f"Akcja modułu **{module}** została ustawiona na **{action}**."
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )


async def setup(bot):
    await bot.add_cog(
        AutoModAction(bot)
    )
