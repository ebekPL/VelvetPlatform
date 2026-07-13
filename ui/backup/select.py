import discord

from ui.backup.controller import BackupController


class BackupSelect(discord.ui.Select):

    def __init__(
        self,
        view
    ):

        self.backup_view = view

        options = [
            discord.SelectOption(
                label=backup,
                value=backup
            )
            for backup in view.backups[:25]
        ]

        super().__init__(
            placeholder="📦 Wybierz backup...",
            min_values=1,
            max_values=1,
            options=options
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        self.backup_view.selected_backup = self.values[0]

        await BackupController.show_details(
            interaction,
            self.backup_view.backup_path,
            self.backup_view
        )
