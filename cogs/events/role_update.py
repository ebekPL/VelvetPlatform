import discord

from discord.ext import commands

from services.colors import INFO
from services.log_service import LogService
from services.log_embed_builder import LogEmbedBuilder
from services.audit_log_service import AuditLogService


class RoleUpdate(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_guild_role_update(
        self,
        before: discord.Role,
        after: discord.Role
    ):

        changes = []

        if before.name != after.name:
            changes.append(f"**Nazwa**\n`{before.name}` → `{after.name}`")

        if before.colour != after.colour:
            changes.append(f"**Kolor**\n`{before.colour}` → `{after.colour}`")

        if before.hoist != after.hoist:
            changes.append(
                f"**Wyświetlana osobno**\n`{before.hoist}` → `{after.hoist}`"
            )

        if before.mentionable != after.mentionable:
            changes.append(
                f"**Mentionable**\n`{before.mentionable}` → `{after.mentionable}`"
            )

        if before.permissions != after.permissions:
            changes.append("**Uprawnienia zostały zmienione.**")

        if before.position != after.position:
            changes.append(
                f"**Pozycja**\n`{before.position}` → `{after.position}`"
            )

        if not changes:
            return

        entry = await AuditLogService.get_entry(
            after.guild,
            discord.AuditLogAction.role_update,
            after.id
        )

        moderator = entry.user if entry else None

        embed = (
            LogEmbedBuilder(
                "✏ Zaktualizowano rolę",
                INFO
            )
            .moderator(moderator)
            .field("🎭 Rola", after.mention)
            .field("📋 Zmiany", "\n\n".join(changes))
            .build()
        )

        await LogService.send_event(
            after.guild,
            "roles",
            embed=embed
        )


async def setup(bot):
    await bot.add_cog(RoleUpdate(bot))
