import discord

from discord.ext import commands
from discord import app_commands

from services.permission_service import PermissionService
from services.dm_service import DMService
from services.moderation_service import ModerationService
from services.moderation_log_service import ModerationLogService


class Kick(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="kick",
        description="Wyrzuca użytkownika z serwera."
    )
    @app_commands.default_permissions(
        kick_members=True
    )
    @app_commands.describe(
        member="Użytkownik",
        reason="Powód"
    )
    async def kick(
        self,
        interaction: discord.Interaction,
        member: discord.Member,
        reason: str = "Brak powodu"
    ):

        await interaction.response.defer(
            ephemeral=True
        )

        allowed, message = PermissionService.can_moderate(
            interaction.guild,
            interaction.user,
            member
        )

        if not allowed:
            return await interaction.followup.send(
                message,
                ephemeral=True
            )

        await DMService.send_kick(
            member,
            interaction.guild,
            reason
        )

        await ModerationService.kick(
            member,
            interaction.user,
            reason
        )

        await ModerationLogService.kick(
            interaction.guild,
            interaction.user,
            member,
            reason
        )

        await interaction.followup.send(
            f"✅ {member.mention} został wyrzucony z serwera.",
            ephemeral=True
        )


async def setup(bot):
    await bot.add_cog(
        Kick(bot)
    )
