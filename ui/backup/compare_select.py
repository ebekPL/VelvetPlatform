import discord


class BackupCompareSelect(discord.ui.Select):

    def __init__(
        self,
        view,
        placeholder,
        target
    ):

        self.compare_view = view
        self.target = target

        options = [
            discord.SelectOption(
                label=backup,
                value=backup
            )
            for backup in view.backups[:25]
        ]

        super().__init__(
            placeholder=placeholder,
            min_values=1,
            max_values=1,
            options=options
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        if self.target == 1:
            self.compare_view.first_backup = self.values[0]
        else:
            self.compare_view.second_backup = self.values[0]

        await interaction.response.defer()
