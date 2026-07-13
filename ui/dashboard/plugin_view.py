import discord

from ui.core.base_view import BaseView
from ui.dashboard.plugin_controller import PluginController
from ui.core.view_manager import ViewManager


class PluginView(BaseView):

    def __init__(self, plugin):

        async def home(interaction):

            from ui.dashboard.dashboard_view import DashboardView

            embed = discord.Embed(
                title="🌌 Velvet Manager",
                description="## Wybierz moduł",
                color=discord.Color.blurple()
            )

            await ViewManager.show(
                interaction,
                embed=embed,
                view=DashboardView()
            )

        super().__init__(
            home_callback=home
        )

        self.plugin = plugin

        row = 0
        col = 0

        def add(button):

            nonlocal row
            nonlocal col

            button.row = row
            self.add_item(button)

            col += 1

            if col == 2:
                col = 0
                row += 1

        if plugin.capabilities.get("panel"):
            add(PanelButton(plugin))

        if plugin.capabilities.get("settings"):
            add(SettingsButton(plugin))

        if plugin.capabilities.get("statistics"):
            add(StatisticsButton(plugin))

        if plugin.capabilities.get("documentation"):
            add(DocumentationButton(plugin))

        if plugin.capabilities.get("search"):
            add(SearchButton(plugin))


class PanelButton(discord.ui.Button):

    def __init__(self, plugin):

        self.plugin = plugin

        super().__init__(
            label="▶ Panel",
            style=discord.ButtonStyle.success
        )

    async def callback(self, interaction):

        await PluginController.panel(
            interaction,
            self.plugin
        )


class SettingsButton(discord.ui.Button):

    def __init__(self, plugin):

        self.plugin = plugin

        super().__init__(
            label="⚙ Settings",
            style=discord.ButtonStyle.secondary
        )

    async def callback(self, interaction):

        await PluginController.settings(
            interaction,
            self.plugin
        )


class StatisticsButton(discord.ui.Button):

    def __init__(self, plugin):

        self.plugin = plugin

        super().__init__(
            label="📊 Statistics",
            style=discord.ButtonStyle.primary
        )

    async def callback(self, interaction):

        await PluginController.statistics(
            interaction,
            self.plugin
        )


class DocumentationButton(discord.ui.Button):

    def __init__(self, plugin):

        self.plugin = plugin

        super().__init__(
            label="📚 Documentation",
            style=discord.ButtonStyle.secondary
        )

    async def callback(self, interaction):

        await PluginController.documentation(
            interaction,
            self.plugin
        )


class SearchButton(discord.ui.Button):

    def __init__(self, plugin):

        self.plugin = plugin

        super().__init__(
            label="🔍 Search",
            style=discord.ButtonStyle.secondary
        )

    async def callback(self, interaction):

        await PluginController.search(
            interaction,
            self.plugin
        )
