import discord

from ui.core.base_view import BaseView
from ui.dashboard.dashboard_builder import DashboardBuilder
from ui.dashboard.dashboard_controller import DashboardController


class DashboardView(BaseView):

    def __init__(self):

        super().__init__(timeout=300)

        cards = DashboardBuilder.build()

        row = 0

        for index, card in enumerate(cards):

            self.add_item(
                DashboardButton(
                    card,
                    row=row
                )
            )

            if (index + 1) % 5 == 0:
                row += 1


class DashboardButton(discord.ui.Button):

    def __init__(
        self,
        card,
        row=0
    ):

        self.card = card

        super().__init__(
            label=card.title,
            emoji=card.emoji,
            style=(
                discord.ButtonStyle.green
                if card.enabled
                else discord.ButtonStyle.red
            ),
            row=row
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await DashboardController.open_plugin(
            interaction,
            self.card.plugin_id
        )
