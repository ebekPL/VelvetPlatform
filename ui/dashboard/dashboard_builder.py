from services.plugins.plugin_registry import PluginRegistry

from ui.dashboard.dashboard_card import DashboardCard


class DashboardBuilder:

    @staticmethod
    def build():

        cards = []

        for plugin in PluginRegistry.with_capability(
            "dashboard"
        ):

            module = plugin.module or {}

            cards.append(

                DashboardCard(

                    plugin_id=plugin.id,

                    title=plugin.name,

                    emoji=module.get(
                        "emoji",
                        "📦"
                    ),

                    description=plugin.description,

                    enabled=plugin.config.get(
                        "enabled",
                        True
                    ),

                    statistics=getattr(
                        plugin,
                        "statistics",
                        {}
                    )

                )

            )

        cards.sort(
            key=lambda c: c.title.lower()
        )

        return cards
