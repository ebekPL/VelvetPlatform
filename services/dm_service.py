import discord

from services.embed_service import EmbedService
from services.colors import INFO, ERROR, WARNING


class DMService:

    @staticmethod
    async def send_ban(
        member: discord.Member,
        guild: discord.Guild,
        reason: str
    ):

        embed = EmbedService.create(
            "🔨 Zostałeś zbanowany",
            ERROR
        )

        embed.description = (
            f"**Serwer:** {guild.name}\n"
            f"**Powód:** {reason}"
        )

        try:
            await member.send(embed=embed)
        except discord.Forbidden:
            pass

    @staticmethod
    async def send_kick(
        member: discord.Member,
        guild: discord.Guild,
        reason: str
    ):

        embed = EmbedService.create(
            "👢 Zostałeś wyrzucony",
            WARNING
        )

        embed.description = (
            f"**Serwer:** {guild.name}\n"
            f"**Powód:** {reason}"
        )

        try:
            await member.send(embed=embed)
        except discord.Forbidden:
            pass

    @staticmethod
    async def send_timeout(
        member: discord.Member,
        guild: discord.Guild,
        minutes: int,
        reason: str
    ):

        embed = EmbedService.create(
            "⏳ Otrzymałeś timeout",
            INFO
        )

        embed.description = (
            f"**Serwer:** {guild.name}\n"
            f"**Czas:** {minutes} minut\n"
            f"**Powód:** {reason}"
        )

        try:
            await member.send(embed=embed)
        except discord.Forbidden:
            pass

