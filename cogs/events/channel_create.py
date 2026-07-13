import discord

from discord.ext import commands

from services.colors import SUCCESS
from services.log_service import LogService
from services.log_embed_builder import LogEmbedBuilder
from services.audit_log_service import AuditLogService
from services.antinuke_service import AntiNukeService


class ChannelCreate(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_guild_channel_create(
        self,
        channel: discord.abc.GuildChannel
    ):

        entry = await AuditLogService.get_entry(
            channel.guild,
            discord.AuditLogAction.channel_create,
            channel.id
        )

        moderator = entry.user if entry else None

        embed = (
            LogEmbedBuilder(
                "📁 Utworzono kanał",
                SUCCESS
            )
            .moderator(moderator)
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
                "channel_create"
            )


async def setup(bot):
    await bot.add_cog(ChannelCreate(bot))
