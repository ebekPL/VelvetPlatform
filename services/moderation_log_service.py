import discord

from services.embed_service import EmbedService
from services.log_service import LogService
from services.colors import ERROR, WARNING


class ModerationLogService:

    @staticmethod
    async def ban(guild, moderator, member, reason):

        embed = EmbedService.create("🔨 Ban", ERROR)

        embed.add_field(name="👤 Użytkownik", value=member.mention, inline=False)
        embed.add_field(name="🛡 Moderator", value=moderator.mention, inline=False)
        embed.add_field(name="📝 Powód", value=reason, inline=False)

        await LogService.send_event(
            guild,
            "moderation",
            embed=embed
        )

    @staticmethod
    async def kick(guild, moderator, member, reason):

        embed = EmbedService.create("👢 Kick", WARNING)

        embed.add_field(name="👤 Użytkownik", value=member.mention, inline=False)
        embed.add_field(name="🛡 Moderator", value=moderator.mention, inline=False)
        embed.add_field(name="📝 Powód", value=reason, inline=False)

        await LogService.send_event(
            guild,
            "moderation",
            embed=embed
        )

    @staticmethod
    async def timeout(
        guild,
        moderator,
        member,
        minutes,
        reason
    ):

        embed = EmbedService.create(
            "⏳ Timeout",
            WARNING
        )

        embed.add_field(name="👤 Użytkownik", value=member.mention, inline=False)
        embed.add_field(name="🛡 Moderator", value=moderator.mention, inline=False)
        embed.add_field(name="⏱ Czas", value=f"{minutes} minut", inline=True)
        embed.add_field(name="📝 Powód", value=reason, inline=False)

        await LogService.send_event(
            guild,
            "moderation",
            embed=embed
        )
