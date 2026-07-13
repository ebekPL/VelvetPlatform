from services.settings.settings_types import (
    ToggleSetting,
    NumberSetting,
    SelectSetting
)


class SettingsValidator:

    @staticmethod
    def validate(
        setting,
        value
    ):

        if isinstance(setting, ToggleSetting):

            return bool(value)

        if isinstance(setting, NumberSetting):

            value = int(value)

            if value < setting.minimum:
                value = setting.minimum

            if value > setting.maximum:
                value = setting.maximum

            return value

        if isinstance(setting, SelectSetting):

            if value not in setting.values:
                return setting.default

            return value

        return value
