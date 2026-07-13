import discord

from discord.ext import commands

from services.colors import ERROR
from services.log_service import LogService
from services.log_embed_builder import LogEmbedBuilder
from services.audit_log_service import AuditLogService
from services.antinuke_service import AntiNukeService


class RoleDelete(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_guild_role_delete(
        self,
        role: discord.Role
    ):

        entry = await AuditLogService.get_entry(
            role.guild,
            discord.AuditLogAction.role_delete,
            role.id
        )

        moderator = entry.user if entry else None

        reason = (
            entry.reason
            if entry and entry.reason
            else "Brak"
        )

        embed = (
            LogEmbedBuilder(
                "🗑 Usunięto rolę",
                ERROR
            )
            .moderator(moderator)
            .reason(reason)
            .field("🎭 Nazwa", role.name)
            .field("🎨 Kolor", str(role.colour))
            .build()
        )

        await LogService.send_event(
            role.guild,
            "roles",
            embed=embed
        )

        if moderator:
            await AntiNukeService.check(
                role.guild,
                moderator,
                "role_delete"
            )


async def setup(bot):
    await bot.add_cog(RoleDelete(bot))
