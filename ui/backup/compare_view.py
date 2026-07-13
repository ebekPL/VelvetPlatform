from pathlib import Path

import discord

from ui.backup.compare_select import BackupCompareSelect
from services.backup_compare_service import BackupCompareService


class BackupCompareView(discord.ui.View):

    def __init__(
        self,
        guild,
        backups
    ):

        super().__init__(timeout=300)

        self.guild = guild
        self.backups = backups

        self.first_backup = None
        self.second_backup = None

        self.add_item(
            BackupCompareSelect(
                self,
                "📦 Wybierz pierwszy backup...",
                1
            )
        )

        self.add_item(
            BackupCompareSelect(
                self,
                "📦 Wybierz drugi backup...",
                2
            )
        )

    @discord.ui.button(
        label="📊 Porównaj",
        style=discord.ButtonStyle.blurple
    )
    async def compare(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        if self.first_backup is None or self.second_backup is None:

            await interaction.response.send_message(
                "❌ Wybierz oba backupy.",
                ephemeral=True
            )

            return

        first = (
            Path("backups")
            / str(self.guild.id)
            / self.first_backup
        )

        second = (
            Path("backups")
            / str(self.guild.id)
            / self.second_backup
        )

        result = BackupCompareService.compare(
            first,
            second
        )

        embed = discord.Embed(
            title="📊 Porównanie backupów",
            color=discord.Color.blurple()
        )

        embed.add_field(
            name="🎭 Role",
            value=(
                f"➕ {', '.join(result['roles_added']) or 'Brak'}\n"
                f"➖ {', '.join(result['roles_removed']) or 'Brak'}"
            ),
            inline=False
        )

        embed.add_field(
            name="📁 Kategorie",
            value=(
                f"➕ {', '.join(result['categories_added']) or 'Brak'}\n"
                f"➖ {', '.join(result['categories_removed']) or 'Brak'}"
            ),
            inline=False
        )

        embed.add_field(
            name="💬 Kanały",
            value=(
                f"➕ {', '.join(result['channels_added']) or 'Brak'}\n"
                f"➖ {', '.join(result['channels_removed']) or 'Brak'}"
            ),
            inline=False
        )

        embed.add_field(
            name="😀 Emoji",
            value=(
                f"➕ {', '.join(result['emojis_added']) or 'Brak'}\n"
                f"➖ {', '.join(result['emojis_removed']) or 'Brak'}"
            ),
            inline=False
        )

        embed.add_field(
            name="🎟 Stickery",
            value=(
                f"➕ {', '.join(result['stickers_added']) or 'Brak'}\n"
                f"➖ {', '.join(result['stickers_removed']) or 'Brak'}"
            ),
            inline=False
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )
