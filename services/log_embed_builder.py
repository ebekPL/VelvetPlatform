import discord

from services.embed_service import EmbedService


class LogEmbedBuilder:

    def __init__(
        self,
        title: str,
        color: int
    ):

        self.embed = EmbedService.create(
            title,
            color
        )

    def field(
        self,
        name: str,
        value,
        inline: bool = False
    ):

        self.embed.add_field(
            name=name,
            value=str(value),
            inline=inline
        )

        return self

    def user(
        self,
        user: discord.abc.User
    ):

        self.embed.add_field(
            name="👤 Użytkownik",
            value=f"{user.mention}\n`{user.id}`",
            inline=False
        )

        return self

    def moderator(
        self,
        moderator
    ):

        value = (
            moderator.mention
            if moderator
            else "Nieznany"
        )

        self.embed.add_field(
            name="👮 Moderator",
            value=value,
            inline=False
        )

        return self

    def reason(
        self,
        reason
    ):

        self.embed.add_field(
            name="📝 Powód",
            value=reason or "Brak",
            inline=False
        )

        return self

    def build(self):

        return self.embed
