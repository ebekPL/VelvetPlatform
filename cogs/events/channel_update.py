import discord

from discord.ext import commands

from services.colors import INFO
from services.log_service import LogService
from services.log_embed_builder import LogEmbedBuilder
from services.audit_log_service import AuditLogService


class ChannelUpdate(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_guild_channel_update(
        self,
        before: discord.abc.GuildChannel,
        after: discord.abc.GuildChannel
    ):

        changes = []

        if before.name != after.name:
            changes.append(
                f"**Nazwa**\n`{before.name}` → `{after.name}`"
            )

        if hasattr(before, "topic") and before.topic != after.topic:
            changes.append(
                f"**Temat**\n`{before.topic or 'Brak'}` → `{after.topic or 'Brak'}`"
            )

        if (
            hasattr(before, "slowmode_delay")
            and before.slowmode_delay != after.slowmode_delay
        ):
            changes.append(
                f"**Slowmode**\n`{before.slowmode_delay}s` → `{after.slowmode_delay}s`"
            )

        if not changes:
            return

        entry = await AuditLogService.get_entry(
            after.guild,
            discord.AuditLogAction.channel_update,
            after.id
        )

        moderator = entry.user if entry else None

        embed = (
            LogEmbedBuilder(
                "✏ Zaktualizowano kanał",
                INFO
            )
            .moderator(moderator)
            .field("📂 Kanał", after.mention)
            .field("📋 Zmiany", "\n\n".join(changes))
            .build()
        )

        await LogService.send_event(
            after.guild,
            "channels",
            embed=embed
        )


async def setup(bot):
    await bot.add_cog(ChannelUpdate(bot))
