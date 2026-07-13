import discord

from discord.ext import commands

from services.embed_service import EmbedService
from services.log_service import LogService
from services.colors import WARNING


class BulkMessageDelete(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_bulk_message_delete(
        self,
        messages: list[discord.Message]
    ):

        if not messages:
            return

        guild = messages[0].guild

        if guild is None:
            return

        channel = messages[0].channel

        embed = EmbedService.create(
            "🧹 Masowo usunięto wiadomości",
            WARNING
        )

        embed.add_field(
            name="📍 Kanał",
            value=channel.mention,
            inline=False
        )

        embed.add_field(
            name="🗑 Liczba wiadomości",
            value=str(len(messages)),
            inline=False
        )

        await LogService.send_event(
            guild,
            "messages",
            embed=embed
        )


async def setup(bot):
    await bot.add_cog(
        BulkMessageDelete(bot)
    )
