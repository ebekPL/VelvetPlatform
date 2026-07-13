import discord

from discord.ext import commands

from services.embed_service import EmbedService
from services.log_service import LogService
from services.audit_log_service import AuditLogService
from services.colors import ERROR


class MemberUnban(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_unban(
        self,
        guild: discord.Guild,
        user: discord.User
    ):

        entry = await AuditLogService.get_entry(
            guild,
            discord.AuditLogAction.unban,
            user.id
        )

        moderator = (
            entry.user.mention
            if entry
            else "Nieznany"
        )

        reason = (
            entry.reason
            if entry and entry.reason
            else "Brak"
        )

        embed = EmbedService.create(
            "🔓 Użytkownik odbanowany",
            ERROR
        )

        embed.add_field(
            name="👤 Użytkownik",
            value=f"{user.mention}\n`{user.id}`",
            inline=False
        )

        embed.add_field(
            name="👮 Moderator",
            value=moderator,
            inline=False
        )

        embed.add_field(
            name="📝 Powód",
            value=reason,
            inline=False
        )

        await LogService.send_event(
            guild,
            "members",
            embed=embed
        )


async def setup(bot):
    await bot.add_cog(
        MemberUnban(bot)
    )
