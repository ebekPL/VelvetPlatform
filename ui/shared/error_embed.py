import discord


def error_embed(
    description
):

    return discord.Embed(
        title="❌ Błąd",
        description=description,
        color=discord.Color.red()
    )
