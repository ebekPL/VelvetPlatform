import discord

from discord.ext import commands

from services.colors import SUCCESS
from services.log_service import LogService
from services.log_embed_builder import LogEmbedBuilder
from services.audit_log_service import AuditLogService
from services.antinuke_service import AntiNukeService


class RoleCreate(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_guild_role_create(
        self,
        role: discord.Role
    ):

        entry = await AuditLogService.get_entry(
            role.guild,
            discord.AuditLogAction.role_create,
            role.id
        )

        moderator = entry.user if entry else None

        embed = (
            LogEmbedBuilder(
                "🎭 Utworzono rolę",
                SUCCESS
            )
            .moderator(moderator)
            .field("🎭 Nazwa", role.name)
            .field("🎨 Kolor", str(role.colour))
            .field("📌 Pozycja", role.position)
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
                "role_create"
            )


async def setup(bot):
    await bot.add_cog(RoleCreate(bot))
