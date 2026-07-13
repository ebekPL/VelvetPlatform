import discord

from discord.ext import commands
from discord import app_commands

from services.case_service import CaseService
from services.embed_service import EmbedService
from services.colors import INFO


ACTION_ICONS = {
    "ban": "🔨",
    "kick": "👢",
    "timeout": "⏳",
    "untimeout": "🔓",
    "warn": "⚠"
}


class Cases(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="cases",
        description="Wyświetla listę spraw użytkownika."
    )
    @app_commands.default_permissions(
        moderate_members=True
    )
    async def cases(
        self,
        interaction: discord.Interaction,
        member: discord.Member
    ):

        rows = CaseService.get_cases(
            interaction.guild.id,
            member.id
        )

        embed = EmbedService.create(
            f"📁 Sprawy • {member}",
            INFO
        )

        if not rows:

            embed.description = "Brak spraw."

        else:

            text = ""

            for row in rows:

                icon = ACTION_ICONS.get(
                    row["action"],
                    "📄"
                )

                status = (
                    "🟢"
                    if row["active"]
                    else "🔴"
                )

                text += (
                    f"**Case #{row['id']}** {status}\n"
                    f"{icon} {row['action'].title()}\n"
                    f"📝 {row['reason']}\n\n"
                )

            embed.description = text

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )


async def setup(bot):
    await bot.add_cog(Cases(bot))
