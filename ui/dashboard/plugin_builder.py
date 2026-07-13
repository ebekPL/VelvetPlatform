import discord


class PluginBuilder:

    @staticmethod
    def build(plugin):

        module = plugin.module or {}

        embed = discord.Embed(
            title=f"{module.get('emoji', '📦')} {plugin.name}",
            description=plugin.description,
            color=discord.Color.blurple()
        )

        enabled = plugin.config.get(
            "enabled",
            True
        )

        status = (
            "🟢 Enabled"
            if enabled
            else
            "🔴 Disabled"
        )

        embed.add_field(
            name="Status",
            value=status,
            inline=True
        )

        embed.add_field(
            name="Version",
            value=getattr(
                plugin,
                "version",
                "Unknown"
            ),
            inline=True
        )

        embed.add_field(
            name="Author",
            value=getattr(
                plugin,
                "author",
                "Velvet"
            ),
            inline=True
        )

        mapping = {
            "panel": "▶ Panel",
            "settings": "⚙ Settings",
            "statistics": "📊 Statistics",
            "documentation": "📚 Documentation",
            "search": "🔍 Search",
            "dashboard": "🏠 Dashboard"
        }

        capabilities = [
            label
            for capability, label in mapping.items()
            if plugin.capabilities.get(capability)
        ]

        embed.add_field(
            name="Dostępne funkcje",
            value=(
                "\n".join(capabilities)
                if capabilities
                else
                "Brak"
            ),
            inline=False
        )

        return embed
