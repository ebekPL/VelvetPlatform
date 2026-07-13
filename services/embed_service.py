import discord


class EmbedService:

    @staticmethod
    def create(
        title: str,
        color: int = 0x5865F2
    ):

        embed = discord.Embed(
            title=title,
            color=color,
            timestamp=discord.utils.utcnow()
        )

        embed.set_footer(
            text="Velvet Manager"
        )

        return embed
