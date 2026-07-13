from ui.core.view_manager import ViewManager

from ui.dashboard.plugin_builder import PluginBuilder

from ui.settings.renderer import SettingsRenderer
from ui.settings.main_view import SettingsView

from services.statistics.statistics_service import StatisticsService

from ui.documentation.controller import DocumentationController


class PluginController:

    @staticmethod
    async def panel(
        interaction,
        plugin
    ):

        if hasattr(plugin, "open_dashboard"):
            await plugin.open_dashboard(interaction)
            return

        from ui.dashboard.plugin_view import PluginView

        await ViewManager.show(
            interaction,
            embed=PluginBuilder.build(plugin),
            view=PluginView(plugin)
        )

    @staticmethod
    async def settings(
        interaction,
        plugin
    ):

        await ViewManager.show(
            interaction,
            embed=SettingsRenderer.build_embed(
                interaction.guild.id,
                plugin
            ),
            view=SettingsView(
                interaction.guild.id,
                plugin
            )
        )

    @staticmethod
    async def statistics(
        interaction,
        plugin
    ):

        import discord

        from ui.dashboard.plugin_view import PluginView

        stats = await StatisticsService.plugin(
            plugin.id
        )

        embed = discord.Embed(
            title=f"📊 {plugin.name}",
            description=plugin.description,
            color=discord.Color.blurple()
        )

        if stats:

            for key, value in stats.items():

                embed.add_field(
                    name=str(key),
                    value=str(value),
                    inline=True
                )

        else:

            embed.description += "\n\nBrak dostępnych statystyk."

        embed.add_field(
            name="📦 Version",
            value=getattr(plugin, "version", "Unknown"),
            inline=True
        )

        embed.add_field(
            name="👤 Author",
            value=getattr(plugin, "author", "Velvet"),
            inline=True
        )

        await ViewManager.show(
            interaction,
            embed=embed,
            view=PluginView(plugin)
        )

    @staticmethod
    async def documentation(
        interaction,
        plugin
    ):

        from ui.dashboard.plugin_view import PluginView

        await DocumentationController.show_module(
            interaction,
            plugin.id,
            PluginView(plugin)
        )

    @staticmethod
    async def search(
        interaction,
        plugin
    ):

        from ui.search.main_view import SearchView

        await SearchView.show(
            interaction
        )
