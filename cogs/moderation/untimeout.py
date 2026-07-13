import discord

from discord.ext import commands
from discord import app_commands

from services.permission_service import PermissionService
from services.moderation_service import ModerationService
from services.moderation_log_service import ModerationLogService


class UnTimeout(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="untimeout",
        description="Usuwa timeout użytkownika."
    )
    @app_commands.default_permissions(
        moderate_members=True
    )
    @app_commands.describe(
        member="Użytkownik"
    )
    async def untimeout(
        self,
        interaction: discord.Interaction,
        member: discord.Member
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

        await ModerationService.untimeout(
            member,
            interaction.user
        )

        await ModerationLogService.timeout(
            interaction.guild,
            interaction.user,
            member,
            0,
            "Usunięto timeout"
        )

        await interaction.followup.send(
            f"✅ Usunięto timeout użytkownika {member.mention}.",
            ephemeral=True
        )


async def setup(bot):
    await bot.add_cog(
        UnTimeout(bot)
    )
