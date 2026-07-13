from services.config.config_service import ConfigService
from services.events.event_bus import EventBus
from services.settings.settings_validator import SettingsValidator

from ui.settings.renderer import SettingsRenderer
from ui.core.view_manager import ViewManager


class SettingsController:

    @staticmethod
    async def update(
        interaction,
        plugin,
        setting,
        value
    ):

        guild = interaction.guild
        guild_id = guild.id

        value = SettingsValidator.validate(
            setting,
            value
        )

        ConfigService.set(
            guild_id,
            plugin.id,
            setting.id,
            value
        )

        await EventBus.emit(
            "settings_changed",
            guild=guild,
            plugin=plugin.id,
            setting=setting.id,
            value=value,
            user=interaction.user
        )

        from ui.settings.main_view import SettingsView

        await ViewManager.refresh(
            interaction,
            embed=SettingsRenderer.build_embed(
                guild_id,
                plugin,
                guild
            ),
            view=SettingsView(
                guild_id,
                plugin
            )
        )
