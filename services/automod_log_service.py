import discord

from services.embed_service import EmbedService
from services.log_service import LogService
from services.colors import WARNING


class AutoModLogService:

    @staticmethod
    async def log(
        message,
        result
    ):

        embed = EmbedService.create(
            "🛡 AutoMod",
            WARNING
        )

        embed.add_field(name="👤 Użytkownik", value=message.author.mention, inline=False)
        embed.add_field(name="📍 Kanał", value=message.channel.mention, inline=False)
        embed.add_field(name="🔍 Detector", value=result.detector.value, inline=True)
        embed.add_field(name="⚡ Akcja", value=result.action.value, inline=True)
        embed.add_field(name="📝 Powód", value=result.reason, inline=False)

        if message.content:
            embed.add_field(
                name="💬 Wiadomość",
                value=message.content[:1000],
                inline=False
            )

        await LogService.send_event(
            message.guild,
            "automod",
            embed=embed
        )
