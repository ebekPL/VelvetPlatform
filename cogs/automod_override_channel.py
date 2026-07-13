import discord

from discord.ext import commands
from discord import app_commands

from services.automod.override_service import OverrideService


class AutoModOverrideChannel(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="automod_override_channel",
        description="Ignoruje kanał dla wybranego modułu AutoModa."
    )
    @app_commands.default_permissions(
        administrator=True
    )
    async def automod_override_channel(
        self,
        interaction: discord.Interaction,
        detector: str,
        channel: discord.TextChannel
    ):

        OverrideService.add_channel(
            interaction.guild.id,
            detector.lower(),
            channel.id
        )

        await interaction.response.send_message(
            f"✅ Kanał {channel.mention} został wyłączony dla modułu **{detector}**.",
            ephemeral=True
        )


async def setup(bot):

    await bot.add_cog(
        AutoModOverrideChannel(bot)
    )
