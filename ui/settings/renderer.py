import discord

from services.config.config_service import ConfigService
from services.settings.settings_types import (
    ToggleSetting,
    NumberSetting,
    SelectSetting,
    ChannelSetting,
    RoleSetting
)


class SettingsRenderer:

    @staticmethod
    def build_embed(
        guild_id: int,
        plugin,
        guild: discord.Guild | None = None
    ):

        embed = discord.Embed(
            title=f"⚙️ {plugin.name}",
            description=plugin.description,
            color=discord.Color.blurple()
        )

        for setting in plugin.settings:

            value = ConfigService.get(
                guild_id,
                plugin.id,
                setting.id,
                setting.default
            )

            if isinstance(setting, ToggleSetting):

                display = "🟢 Enabled" if value else "🔴 Disabled"

            elif isinstance(setting, NumberSetting):

                display = str(value)

            elif isinstance(setting, SelectSetting):

                display = str(value)

            elif isinstance(setting, ChannelSetting):

                if guild and value:

                    channel = guild.get_channel(value)

                    display = channel.mention if channel else "⚠️ Nie znaleziono"

                else:

                    display = "Nie skonfigurowano"

            elif isinstance(setting, RoleSetting):

                if guild and value:

                    role = guild.get_role(value)

                    display = role.mention if role else "⚠️ Nie znaleziono"

                else:

                    display = "Nie skonfigurowano"

            else:

                display = str(value)

            embed.add_field(
                name=setting.name,
                value=display,
                inline=False
            )

        embed.set_footer(
            text=f"{len(plugin.settings)} ustawień"
        )

        return embed
