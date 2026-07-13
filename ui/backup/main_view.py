from pathlib import Path

import discord

from ui.core.base_view import BaseView

from ui.backup.select import BackupSelect
from ui.backup.controller import BackupController


class BackupMainView(BaseView):

    def __init__(
        self,
        guild,
        backups
    ):

        super().__init__(
            timeout=300
        )

        self.guild = guild
        self.backups = backups

        self.selected_backup = None

        self.add_item(
            BackupSelect(self)
        )

    @property
    def backup_path(self):

        if self.selected_backup is None:
            return None

        return (
            Path("backups")
            / str(self.guild.id)
            / self.selected_backup
        )

    @discord.ui.button(
        label="ℹ Informacje",
        style=discord.ButtonStyle.blurple
    )
    async def info(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        if self.backup_path is None:

            await interaction.response.send_message(
                "❌ Najpierw wybierz backup.",
                ephemeral=True
            )

            return

        await BackupController.show_details(
            interaction,
            self.backup_path,
            self
        )

    @discord.ui.button(
        label="♻ Przywróć",
        style=discord.ButtonStyle.green
    )
    async def restore(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        if self.backup_path is None:

            await interaction.response.send_message(
                "❌ Najpierw wybierz backup.",
                ephemeral=True
            )

            return

        await BackupController.restore(
            interaction,
            self.guild,
            self.backup_path,
            self
        )

    @discord.ui.button(
        label="🗑 Usuń",
        style=discord.ButtonStyle.red
    )
    async def delete(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        if self.backup_path is None:

            await interaction.response.send_message(
                "❌ Najpierw wybierz backup.",
                ephemeral=True
            )

            return

        await BackupController.delete(
            interaction,
            self.guild,
            self.backup_path,
            self.selected_backup,
            self
        )
