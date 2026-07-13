import discord

from discord import app_commands
from discord.ext import commands

from services.automod.settings_service import AutoModSettingsService


class AutoModIgnoreAdmins(commands.Cog):

    def __init__(self, bot):

        self.bot = bot

    @app_commands.command(
        name="automod_ignore_admins",
        description="Ustaw, czy AutoMod ma ignorować administratorów."
    )
    @app_commands.default_permissions(
        administrator=True
    )
    async def automod_ignore_admins(
        self,
        interaction: discord.Interaction,
        enabled: bool
    ):

        AutoModSettingsService.set_ignore_admins(
            interaction.guild.id,
            enabled
        )

        await interaction.response.send_message(

            f"✅ ignore_admins ustawiono na **{enabled}**.",

            ephemeral=True
        )


async def setup(bot):

    await bot.add_cog(
        AutoModIgnoreAdmins(bot)
    )
