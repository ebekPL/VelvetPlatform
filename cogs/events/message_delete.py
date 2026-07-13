import discord

from discord.ext import commands

from services.embed_service import EmbedService
from services.log_service import LogService
from services.colors import WARNING


class MessageDelete(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message_delete(
        self,
        message: discord.Message
    ):

        if message.guild is None:
            return

        if message.author.bot:
            return

        embed = EmbedService.create(
            "🗑 Usunięto wiadomość",
            WARNING
        )

        embed.add_field(
            name="👤 Autor",
            value=f"{message.author.mention}\n`{message.author.id}`",
            inline=False
        )

        embed.add_field(
            name="📍 Kanał",
            value=message.channel.mention,
            inline=False
        )

        content = message.content.strip()

        if not content:
            content = "*Brak treści.*"

        if len(content) > 1024:
            content = content[:1021] + "..."

        embed.add_field(
            name="💬 Treść",
            value=content,
            inline=False
        )

        if message.attachments:

            files = "\n".join(
                attachment.filename
                for attachment in message.attachments
            )

            if len(files) > 1024:
                files = files[:1021] + "..."

            embed.add_field(
                name="📎 Załączniki",
                value=files,
                inline=False
            )

        await LogService.send_event(
            message.guild,
            "messages",
            embed=embed
        )


async def setup(bot):
    await bot.add_cog(
        MessageDelete(bot)
    )
