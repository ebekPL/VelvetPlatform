import discord

from ui.core.base_view import BaseView
from ui.core.view_manager import ViewManager

from ui.settings.renderer import SettingsRenderer
from ui.settings.components import SettingsComponentFactory


class SettingsView(BaseView):

    def __init__(
        self,
        guild_id,
        plugin
    ):

        from ui.dashboard.plugin_view import PluginView

        async def home(interaction):

            await ViewManager.show(
                interaction,
                embed=discord.Embed(
                    title=f"⚙ {plugin.name}",
                    color=discord.Color.blurple()
                ),
                view=PluginView(plugin)
            )

        super().__init__(
            home_callback=home
        )

        self.guild_id = guild_id
        self.plugin = plugin

        for setting in plugin.settings:

            component = SettingsComponentFactory.create(
                guild_id,
                plugin,
                setting
            )

            if component:
                self.add_item(component)

    @classmethod
    async def show(
        cls,
        interaction,
        plugin
    ):

        await ViewManager.show(
            interaction,
            embed=SettingsRenderer.build_embed(
                interaction.guild.id,
                plugin
            ),
            view=cls(
                interaction.guild.id,
                plugin
            )
        )
