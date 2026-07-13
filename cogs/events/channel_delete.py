import discord

from discord.ext import commands

from services.colors import ERROR
from services.log_service import LogService
from services.log_embed_builder import LogEmbedBuilder
from services.audit_log_service import AuditLogService
from services.antinuke_service import AntiNukeService


class ChannelDelete(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_guild_channel_delete(
        self,
        channel: discord.abc.GuildChannel
    ):

        entry = await AuditLogService.get_entry(
            channel.guild,
            discord.AuditLogAction.channel_delete,
            channel.id
        )

        moderator = entry.user if entry else None

        reason = (
            entry.reason
            if entry and entry.reason
            else "Brak"
        )

        embed = (
            LogEmbedBuilder(
                "🗑 Usunięto kanał",
                ERROR
            )
            .moderator(moderator)
            .reason(reason)
            .field("📂 Nazwa", channel.name)
            .field("🏷 Typ", str(channel.type))
            .build()
        )

        await LogService.send_event(
            channel.guild,
            "channels",
            embed=embed
        )

        if moderator:
            await AntiNukeService.check(
                channel.guild,
                moderator,
                "channel_delete"
            )


async def setup(bot):
    await bot.add_cog(ChannelDelete(bot))
