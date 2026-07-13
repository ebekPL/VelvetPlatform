import discord

from services.automod.statistics_service import AutoModStatisticsService

from ui.core.base_view import BaseView
from ui.core.view_manager import ViewManager
from ui.automod.screens import AutoModScreens


class StatisticsView(BaseView):

    def __init__(
        self,
        guild: discord.Guild
    ):

        super().__init__(home_callback=self.go_home)

        self.guild = guild

    async def go_home(
        self,
        interaction: discord.Interaction
    ):

        from ui.automod.main_view import AutoModMainView

        await ViewManager.show(
            interaction,
            embed=AutoModScreens.dashboard(),
            view=AutoModMainView()
        )

    @staticmethod
    def build_embed(
        guild: discord.Guild
    ):

        data = AutoModStatisticsService.load(guild.id)

        embed = discord.Embed(
            title="📈 Statystyki AutoModa",
            color=discord.Color.green()
        )

        if not data:
            embed.description = "Brak zapisanych statystyk."
            return embed

        total = 0

        for detector, value in sorted(data.items()):
            total += value

            embed.add_field(
                name=detector.capitalize(),
                value=str(value),
                inline=True
            )

        embed.add_field(
            name="📊 Łącznie",
            value=str(total),
            inline=False
        )

        return embed
