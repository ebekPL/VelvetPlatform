import discord

from ui.core.view_manager import ViewManager


class HomeButton(discord.ui.Button):

    def __init__(self, callback):

        super().__init__(
            label="🏠 Dashboard",
            style=discord.ButtonStyle.blurple,
            row=4
        )

        self.callback_fn = callback

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await self.callback_fn(interaction)


class BackButton(discord.ui.Button):

    def __init__(self):

        super().__init__(
            label="◀ Wstecz",
            style=discord.ButtonStyle.secondary,
            row=4
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await ViewManager.back(interaction)


class CloseButton(discord.ui.Button):

    def __init__(self):

        super().__init__(
            label="❌ Zamknij",
            style=discord.ButtonStyle.red,
            row=4
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await ViewManager.close(interaction)
