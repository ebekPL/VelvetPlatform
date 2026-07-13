import discord

from discord.ext import commands
from discord import app_commands

from services.warning_service import WarningService
from services.embed_service import EmbedService
from services.colors import WARNING


class Warnings(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="warnings",
        description="Wyświetla ostrzeżenia użytkownika."
    )
    @app_commands.default_permissions(
        moderate_members=True
    )
    async def warnings(
        self,
        interaction: discord.Interaction,
        member: discord.Member
    ):

        rows = WarningService.get(
            interaction.guild.id,
            member.id
        )

        embed = EmbedService.create(
            f"⚠ Ostrzeżenia • {member}",
            WARNING
        )

        embed.set_thumbnail(
            url=member.display_avatar.url
        )

        if not rows:

            embed.description = (
                "Ten użytkownik nie posiada ostrzeżeń."
            )

        else:

            description = ""

            for row in rows:

                description += (
                    f"**#{row['id']}**\n"
                    f"📝 {row['reason']}\n"
                    f"👮 <@{row['moderator_id']}>\n"
                    f"📅 {row['created_at']}\n\n"
                )

            embed.description = description

        embed.set_footer(
            text=f"Łącznie: {len(rows)} ostrzeżeń"
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )


async def setup(bot):
    await bot.add_cog(
        Warnings(bot)
    )
