import discord

from services.embed_service import EmbedService
from services.log_service import LogService


class BackupLogService:

    @staticmethod
    async def created(
        guild: discord.Guild,
        user: discord.Member,
        filename: str
    ):

        embed = EmbedService.create(
            "📦 Utworzono backup",
            0x57F287
        )

        embed.add_field(
            name="👤 Administrator",
            value=user.mention,
            inline=False
        )

        embed.add_field(
            name="🏠 Serwer",
            value=guild.name,
            inline=False
        )

        embed.add_field(
            name="📄 Plik",
            value=f"`{filename}`",
            inline=False
        )

        await LogService.send_event(
            guild,
            "backup",
            embed=embed
        )

    @staticmethod
    async def restored(
        guild: discord.Guild,
        user: discord.Member,
        filename: str,
        elapsed: float
    ):

        embed = EmbedService.create(
            "♻ Przywrócono backup",
            0x5865F2
        )

        embed.add_field(
            name="👤 Administrator",
            value=user.mention,
            inline=False
        )

        embed.add_field(
            name="📄 Backup",
            value=f"`{filename}`",
            inline=False
        )

        embed.add_field(
            name="⏱ Czas",
            value=f"`{elapsed:.2f}s`",
            inline=False
        )

        await LogService.send_event(
            guild,
            "backup",
            embed=embed
        )

    @staticmethod
    async def deleted(
        guild: discord.Guild,
        user: discord.Member,
        filename: str
    ):

        embed = EmbedService.create(
            "🗑 Usunięto backup",
            0xED4245
        )

        embed.add_field(
            name="👤 Administrator",
            value=user.mention,
            inline=False
        )

        embed.add_field(
            name="📄 Backup",
            value=f"`{filename}`",
            inline=False
        )

        await LogService.send_event(
            guild,
            "backup",
            embed=embed
        )

    @staticmethod
    async def imported(
        guild: discord.Guild,
        user: discord.Member,
        filename: str
    ):

        embed = EmbedService.create(
            "📥 Zaimportowano backup",
            0xFEE75C
        )

        embed.add_field(
            name="👤 Administrator",
            value=user.mention,
            inline=False
        )

        embed.add_field(
            name="📄 Plik",
            value=f"`{filename}`",
            inline=False
        )

        await LogService.send_event(
            guild,
            "backup",
            embed=embed
        )
