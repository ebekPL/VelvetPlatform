import discord


def success_embed(
    description
):

    return discord.Embed(
        title="✅ Sukces",
        description=description,
        color=discord.Color.green()
    )
