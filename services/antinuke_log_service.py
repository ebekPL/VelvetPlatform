import discord

from services.embed_service import EmbedService
from services.log_service import LogService
from services.colors import ERROR


class AntiNukeLogService:

    @staticmethod
    async def detected(
        guild,
        member,
        action,
        punishment,
        count,
        limit
    ):

        embed = EmbedService.create(
            "🛡 AntiNuke - Wykryto zagrożenie",
            ERROR
        )

        embed.add_field(
            name="👤 Użytkownik",
            value=f"{member.mention}\n`{member.id}`",
            inline=False
        )

        embed.add_field(
            name="⚙️ Akcja",
            value=f"`{action}`",
            inline=True
        )

        embed.add_field(
            name="📊 Licznik",
            value=f"`{count}/{limit}`",
            inline=True
        )

        embed.add_field(
            name="⚖️ Kara",
            value=punishment.capitalize(),
            inline=False
        )

        await LogService.send_event(
            guild,
            "antinuke",
            embed=embed
        )
