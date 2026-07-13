import discord

from discord.ext import commands
from discord import app_commands

from services.permission_service import PermissionService
from services.dm_service import DMService
from services.moderation_service import ModerationService
from services.moderation_log_service import ModerationLogService


class Timeout(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="timeout",
        description="Nadaje użytkownikowi timeout."
    )
    @app_commands.default_permissions(
        moderate_members=True
    )
    @app_commands.describe(
        member="Użytkownik",
        minutes="Czas w minutach",
        reason="Powód"
    )
    async def timeout(
        self,
        interaction: discord.Interaction,
        member: discord.Member,
        minutes: app_commands.Range[int, 1, 40320],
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

        await DMService.send_timeout(
            member,
            interaction.guild,
            minutes,
            reason
        )

        await ModerationService.timeout(
            member,
            interaction.user,
            minutes,
            reason
        )

        await ModerationLogService.timeout(
            interaction.guild,
            interaction.user,
            member,
            minutes,
            reason
        )

        await interaction.followup.send(
            f"✅ {member.mention} otrzymał timeout na **{minutes} minut**.",
            ephemeral=True
        )


async def setup(bot):
    await bot.add_cog(
        Timeout(bot)
    )
