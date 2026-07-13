import discord

from ui.components.navigation import (
    HomeButton,
    BackButton,
    CloseButton
)


class BaseView(discord.ui.View):

    def __init__(
        self,
        *,
        home_callback=None,
        timeout=300
    ):

        super().__init__(timeout=timeout)

        self.home_callback = home_callback

        if home_callback:
            self.add_item(
                HomeButton(home_callback)
            )

        self.add_item(
            BackButton()
        )

        self.add_item(
            CloseButton()
        )
