import discord


class BaseRenderer:

    COLOR = discord.Color.blurple()

    @classmethod
    def embed(
        cls,
        title,
        description=None
    ):

        embed = discord.Embed(
            title=title,
            description=description,
            color=cls.COLOR
        )

        return embed
