import discord

from services.plugins.plugin_registry import PluginRegistry

from ui.core.view_manager import ViewManager
from ui.settings.main_view import SettingsView

from ui.automod.overrides_view import OverrideView
from ui.automod.modules_view import ModulesView
from ui.automod.statistics_view import StatisticsView
from ui.automod.screens import AutoModScreens


class AutoModMainView(discord.ui.View):

    def __init__(self):

        super().__init__(timeout=300)

        self.add_item(ModulesButton())
        self.add_item(ActionsButton())
        self.add_item(OverridesButton())
        self.add_item(StatisticsButton())
        self.add_item(SettingsButton())


class ModulesButton(discord.ui.Button):

    def __init__(self):

        super().__init__(
            label="📦 Moduły",
            style=discord.ButtonStyle.blurple
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await ViewManager.show(
            interaction,
            embed=AutoModScreens.modules(),
            view=ModulesView(interaction.guild)
        )


class ActionsButton(discord.ui.Button):

    def __init__(self):

        super().__init__(
            label="⚡ Akcje",
            style=discord.ButtonStyle.green
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await interaction.response.send_message(
            "🚧 Panel akcji jest w trakcie implementacji.",
            ephemeral=True
        )


class OverridesButton(discord.ui.Button):

    def __init__(self):

        super().__init__(
            label="🚫 Wyjątki",
            style=discord.ButtonStyle.red
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await ViewManager.show(
            interaction,
            embed=AutoModScreens.overrides(),
            view=OverrideView()
        )


class StatisticsButton(discord.ui.Button):

    def __init__(self):

        super().__init__(
            label="📈 Statystyki",
            style=discord.ButtonStyle.gray
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await ViewManager.show(
            interaction,
            embed=StatisticsView.build_embed(
                interaction.guild
            ),
            view=StatisticsView(
                interaction.guild
            )
        )


class SettingsButton(discord.ui.Button):

    def __init__(self):

        super().__init__(
            label="⚙️ Ustawienia",
            style=discord.ButtonStyle.gray
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        plugin = PluginRegistry.get("automod")

        await SettingsView.show(
            interaction,
            plugin
        )
