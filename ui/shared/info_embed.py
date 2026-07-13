import discord


def info_embed(
    description
):

    return discord.Embed(
        title="ℹ Informacja",
        description=description,
        color=discord.Color.blurple()
    )
