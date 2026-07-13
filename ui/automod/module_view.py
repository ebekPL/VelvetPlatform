import discord

from services.automod.config_service import AutoModConfigService

from ui.core.base_view import BaseView
from ui.core.view_manager import ViewManager
from ui.automod.screens import AutoModScreens


class ModuleView(BaseView):

    def __init__(
        self,
        guild: discord.Guild,
        module: str
    ):

        super().__init__(
            home_callback=self.go_home,
            back_callback=self.go_back
        )

        self.guild = guild
        self.module = module

        config = AutoModConfigService.get_module(
            guild.id,
            module.lower()
        ) or {}

        self.add_item(ToggleButton(module))

        if "limit" in config:
            self.add_item(NumberButton(module, "limit", -1))
            self.add_item(NumberButton(module, "limit", 1))

        if "window" in config:
            self.add_item(NumberButton(module, "window", -1))
            self.add_item(NumberButton(module, "window", 1))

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

    async def go_back(
        self,
        interaction: discord.Interaction
    ):

        from ui.automod.modules_view import ModulesView

        await ViewManager.show(
            interaction,
            embed=AutoModScreens.modules(),
            view=ModulesView(
                interaction.guild
            )
        )

    @classmethod
    def build_embed(
        cls,
        guild: discord.Guild,
        module: str
    ):

        config = AutoModConfigService.get_module(
            guild.id,
            module.lower()
        ) or {}

        embed = discord.Embed(
            title=f"⚙️ {module}",
            description="Konfiguracja modułu.",
            color=discord.Color.blurple()
        )

        embed.add_field(
            name="Status",
            value="🟢 Włączony" if config.get("enabled") else "🔴 Wyłączony",
            inline=False
        )

        actions = {
            "delete": "Usuń wiadomość",
            "warn": "Ostrzeż",
            "timeout": "Timeout",
            "kick": "Wyrzuć",
            "ban": "Zbanuj"
        }

        if "action" in config:
            embed.add_field(
                name="Akcja",
                value=actions.get(
                    config["action"],
                    config["action"]
                ),
                inline=False
            )

        if "limit" in config:
            embed.add_field(
                name="Limit",
                value=str(config["limit"]),
                inline=True
            )

        if "window" in config:
            embed.add_field(
                name="Okno",
                value=f'{config["window"]} s',
                inline=True
            )

        if "percent" in config:
            embed.add_field(
                name="Procent CAPS",
                value=f'{config["percent"]}%',
                inline=True
            )

        return embed


class ToggleButton(discord.ui.Button):

    def __init__(
        self,
        module
    ):

        self.module = module

        super().__init__(
            label="🟢 Włącz / 🔴 Wyłącz",
            style=discord.ButtonStyle.green,
            row=2
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        config = AutoModConfigService.get_module(
            interaction.guild.id,
            self.module.lower()
        )

        config["enabled"] = not config.get(
            "enabled",
            False
        )

        AutoModConfigService.set_module(
            interaction.guild.id,
            self.module.lower(),
            config
        )

        await ViewManager.refresh(
            interaction,
            embed=ModuleView.build_embed(
                interaction.guild,
                self.module
            ),
            view=ModuleView(
                interaction.guild,
                self.module
            )
        )


class NumberButton(discord.ui.Button):

    def __init__(
        self,
        module,
        key,
        delta
    ):

        self.module = module
        self.key = key
        self.delta = delta

        super().__init__(
            label=f"{'➕' if delta > 0 else '➖'} {key.capitalize()}",
            style=discord.ButtonStyle.secondary,
            row=3
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        config = AutoModConfigService.get_module(
            interaction.guild.id,
            self.module.lower()
        )

        value = config.get(
            self.key,
            0
        )

        value += self.delta

        if value < 1:
            value = 1

        config[self.key] = value

        AutoModConfigService.set_module(
            interaction.guild.id,
            self.module.lower(),
            config
        )

        await ViewManager.refresh(
            interaction,
            embed=ModuleView.build_embed(
                interaction.guild,
                self.module
            ),
            view=ModuleView(
                interaction.guild,
                self.module
            )
        )
