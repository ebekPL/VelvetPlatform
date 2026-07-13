import discord

from discord.ext import commands
from discord import app_commands

from services.case_service import CaseService
from services.embed_service import EmbedService
from services.colors import INFO


ACTION_NAMES = {
    "ban": "🔨 Ban",
    "kick": "👢 Kick",
    "timeout": "⏳ Timeout",
    "untimeout": "🔓 Usunięcie timeoutu",
    "warn": "⚠ Ostrzeżenie"
}


class Case(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="case",
        description="Wyświetla informacje o sprawie."
    )
    @app_commands.default_permissions(
        moderate_members=True
    )
    async def case(
        self,
        interaction: discord.Interaction,
        case_id: int
    ):

        row = CaseService.get(case_id)

        if row is None:

            embed = EmbedService.create(
                "❌ Nie znaleziono sprawy",
                0xED4245
            )

            await interaction.response.send_message(
                embed=embed,
                ephemeral=True
            )

            return

        embed = EmbedService.create(
            f"📁 Case #{row['id']}",
            INFO
        )

        embed.add_field(
            name="⚡ Akcja",
            value=ACTION_NAMES.get(
                row["action"],
                row["action"]
            ),
            inline=False
        )

        embed.add_field(
            name="👤 Użytkownik",
            value=f"<@{row['user_id']}>",
            inline=True
        )

        embed.add_field(
            name="👮 Moderator",
            value=f"<@{row['moderator_id']}>",
            inline=True
        )

        embed.add_field(
            name="📝 Powód",
            value=row["reason"] or "Brak",
            inline=False
        )

        if row["duration"]:

            embed.add_field(
                name="⏱ Czas",
                value=f"{row['duration']} minut",
                inline=True
            )

        embed.add_field(
            name="📅 Data",
            value=row["created_at"],
            inline=False
        )

        embed.add_field(
            name="📌 Status",
            value="🟢 Aktywna" if row["active"] else "🔴 Zamknięta",
            inline=True
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )


async def setup(bot):

    await bot.add_cog(
        Case(bot)
    )
