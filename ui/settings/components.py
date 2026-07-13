import discord

from services.config.config_service import ConfigService
from services.settings.settings_types import (
    ToggleSetting,
    NumberSetting,
    SelectSetting
)

from ui.settings.controller import SettingsController


class SettingsComponentFactory:

    @staticmethod
    def create(
        guild_id,
        plugin,
        setting
    ):

        if isinstance(setting, ToggleSetting):
            return ToggleButton(
                guild_id,
                plugin,
                setting
            )

        if isinstance(setting, NumberSetting):
            return NumberButton(
                guild_id,
                plugin,
                setting
            )

        if isinstance(setting, SelectSetting):
            return SelectMenu(
                guild_id,
                plugin,
                setting
            )

        return None


class ToggleButton(discord.ui.Button):

    def __init__(
        self,
        guild_id,
        plugin,
        setting
    ):

        self.guild_id = guild_id
        self.plugin = plugin
        self.setting = setting

        enabled = ConfigService.get(
            guild_id,
            plugin.id,
            setting.id,
            setting.default
        )

        super().__init__(
            label=(
                f"🟢 {setting.name}"
                if enabled
                else f"🔴 {setting.name}"
            ),
            style=(
                discord.ButtonStyle.green
                if enabled
                else discord.ButtonStyle.red
            )
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        current = ConfigService.get(
            self.guild_id,
            self.plugin.id,
            self.setting.id,
            self.setting.default
        )

        await SettingsController.update(
            interaction,
            self.plugin,
            self.setting,
            not current
        )


class NumberButton(discord.ui.Button):

    def __init__(
        self,
        guild_id,
        plugin,
        setting
    ):

        self.guild_id = guild_id
        self.plugin = plugin
        self.setting = setting

        value = ConfigService.get(
            guild_id,
            plugin.id,
            setting.id,
            setting.default
        )

        super().__init__(
            label=f"{setting.name}: {value}",
            style=discord.ButtonStyle.blurple
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await interaction.response.send_modal(

            NumberModal(
                self.guild_id,
                self.plugin,
                self.setting
            )

        )


class NumberModal(discord.ui.Modal):

    def __init__(
        self,
        guild_id,
        plugin,
        setting
    ):

        super().__init__(
            title=setting.name
        )

        self.guild_id = guild_id
        self.plugin = plugin
        self.setting = setting

        self.value = discord.ui.TextInput(
            label="Nowa wartość",
            default=str(
                ConfigService.get(
                    guild_id,
                    plugin.id,
                    setting.id,
                    setting.default
                )
            )
        )

        self.add_item(
            self.value
        )

    async def on_submit(
        self,
        interaction: discord.Interaction
    ):

        try:

            value = int(
                self.value.value
            )

        except ValueError:

            await interaction.response.send_message(
                "❌ Podaj poprawną liczbę.",
                ephemeral=True
            )

            return

        value = max(
            self.setting.minimum,
            min(
                value,
                self.setting.maximum
            )
        )

        await SettingsController.update(
            interaction,
            self.plugin,
            self.setting,
            value
        )


class SelectMenu(discord.ui.Select):

    def __init__(
        self,
        guild_id,
        plugin,
        setting
    ):

        self.guild_id = guild_id
        self.plugin = plugin
        self.setting = setting

        current = ConfigService.get(
            guild_id,
            plugin.id,
            setting.id,
            setting.default
        )

        super().__init__(
            placeholder=f"{setting.name}: {current}",
            options=[
                discord.SelectOption(
                    label=label,
                    value=value,
                    default=value == current
                )
                for label, value in setting.options
            ]
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await SettingsController.update(
            interaction,
            self.plugin,
            self.setting,
            self.values[0]
        )
