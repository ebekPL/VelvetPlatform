import discord

from discord.ext import commands
from discord import app_commands

from services.history_service import HistoryService
from services.embed_service import EmbedService
from services.colors import INFO


ACTION_ICONS = {
    "ban": "🔨",
    "kick": "👢",
    "timeout": "⏳",
    "untimeout": "🔓",
    "warn": "⚠️"
}


class History(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="history",
        description="Wyświetla historię moderacji użytkownika."
    )
    @app_commands.default_permissions(
        moderate_members=True
    )
    async def history(
        self,
        interaction: discord.Interaction,
        member: discord.Member
    ):

        rows = HistoryService.get_user_history(
            interaction.guild.id,
            member.id
        )

        embed = EmbedService.create(
            f"📜 Historia • {member}",
            INFO
        )

        embed.set_thumbnail(
            url=member.display_avatar.url
        )

        if not rows:

            embed.description = (
                "Brak zapisanej historii moderacji."
            )

        else:

            description = ""

            for row in rows[:10]:

                icon = ACTION_ICONS.get(
                    row["action"],
                    "📌"
                )

                duration = ""

                if row["duration"]:

                    duration = (
                        f"\n⏱ **Czas:** {row['duration']} min"
                    )

                description += (
                    f"{icon} **{row['action'].capitalize()}**\n"
                    f"👮 Moderator: <@{row['moderator_id']}>\n"
                    f"📝 Powód: {row['reason']}"
                    f"{duration}\n"
                    f"📅 {row['created_at']}\n\n"
                )

            embed.description = description

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )


async def setup(bot):

    await bot.add_cog(
        History(bot)
    )
