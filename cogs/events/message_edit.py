import discord

from discord.ext import commands

from services.embed_service import EmbedService
from services.log_service import LogService
from services.colors import INFO


class MessageEdit(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message_edit(
        self,
        before: discord.Message,
        after: discord.Message
    ):

        if before.guild is None:
            return

        if before.author.bot:
            return

        if before.content == after.content:
            return

        embed = EmbedService.create(
            "✏ Edytowano wiadomość",
            INFO
        )

        embed.add_field(
            name="👤 Autor",
            value=f"{before.author.mention}\n`{before.author.id}`",
            inline=False
        )

        embed.add_field(
            name="📍 Kanał",
            value=before.channel.mention,
            inline=False
        )

        old = before.content.strip() or "*Brak treści.*"
        new = after.content.strip() or "*Brak treści.*"

        if len(old) > 1024:
            old = old[:1021] + "..."

        if len(new) > 1024:
            new = new[:1021] + "..."

        embed.add_field(
            name="📝 Przed",
            value=old,
            inline=False
        )

        embed.add_field(
            name="✏ Po",
            value=new,
            inline=False
        )

        embed.add_field(
            name="🔗 Wiadomość",
            value=f"[Przejdź do wiadomości]({after.jump_url})",
            inline=False
        )

        await LogService.send_event(
            before.guild,
            "messages",
            embed=embed
        )


async def setup(bot):
    await bot.add_cog(
        MessageEdit(bot)
    )
