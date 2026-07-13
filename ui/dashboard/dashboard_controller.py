import traceback
import discord

from services.plugins.plugin_registry import PluginRegistry

from ui.dashboard.plugin_builder import PluginBuilder
from ui.dashboard.plugin_view import PluginView


class DashboardController:

    @staticmethod
    async def open_plugin(
        interaction: discord.Interaction,
        plugin_id: str
    ):

        try:

            print(f"[Dashboard] Opening plugin: {plugin_id}")

            plugin = PluginRegistry.get(
                plugin_id
            )

            print(f"[Dashboard] Plugin object: {plugin}")

            if plugin is None:

                await interaction.response.send_message(
                    "❌ Nie znaleziono pluginu.",
                    ephemeral=True
                )

                return

            embed = PluginBuilder.build(
                plugin
            )

            print("[Dashboard] Embed OK")

            view = PluginView(
                plugin
            )

            print("[Dashboard] View OK")

            await interaction.response.edit_message(
                embed=embed,
                view=view
            )

            print("[Dashboard] Finished")

        except Exception:

            traceback.print_exc()

            try:
                await interaction.response.send_message(
                    "❌ Wystąpił wyjątek. Sprawdź konsolę.",
                    ephemeral=True
                )
            except Exception:
                pass
