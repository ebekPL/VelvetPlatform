import discord

from discord.ext import commands
from discord import app_commands

from services.permission_service import PermissionService
from services.warning_service import WarningService
from services.history_service import HistoryService
from services.dm_service import DMService
from services.embed_service import EmbedService
from services.log_service import LogService
from services.colors import WARNING


class Warn(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="warn",
        description="Nadaje ostrzeżenie użytkownikowi."
    )
    @app_commands.default_permissions(
        moderate_members=True
    )
    @app_commands.describe(
        member="Użytkownik",
        reason="Powód ostrzeżenia"
    )
    async def warn(
        self,
        interaction: discord.Interaction,
        member: discord.Member,
        reason: str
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

        WarningService.add(
            interaction.guild.id,
            member.id,
            interaction.user.id,
            reason
        )

        HistoryService.add(
            guild_id=interaction.guild.id,
            user_id=member.id,
            moderator_id=interaction.user.id,
            action="warn",
            reason=reason
        )

        try:
            embed = EmbedService.create(
                "⚠️ Otrzymałeś ostrzeżenie",
                WARNING
            )

            embed.description = (
                f"**Serwer:** {interaction.guild.name}\n"
                f"**Powód:** {reason}"
            )

            await member.send(embed=embed)

        except discord.Forbidden:
            pass

        log = EmbedService.create(
            "⚠️ Ostrzeżenie",
            WARNING
        )

        log.add_field(
            name="👤 Użytkownik",
            value=member.mention,
            inline=False
        )

        log.add_field(
            name="👮 Moderator",
            value=interaction.user.mention,
            inline=False
        )

        log.add_field(
            name="📝 Powód",
            value=reason,
            inline=False
        )

        await LogService.send(
            interaction.guild,
            log
        )

        count = WarningService.count(
            interaction.guild.id,
            member.id
        )

        await interaction.followup.send(
            f"✅ {member.mention} otrzymał ostrzeżenie.\n"
            f"📌 Łącznie ostrzeżeń: **{count}**",
            ephemeral=True
        )


async def setup(bot):
    await bot.add_cog(Warn(bot))
