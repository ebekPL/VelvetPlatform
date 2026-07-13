import discord


def warning_embed(
    description
):

    return discord.Embed(
        title="⚠ Ostrzeżenie",
        description=description,
        color=discord.Color.orange()
    )
