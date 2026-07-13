from services.automod.config_service import AutoModConfigService


class AutoModSettingsService:

    @staticmethod
    def set_ignore_admins(
        guild_id: int,
        value: bool
    ):

        data = AutoModConfigService.load(
            guild_id
        )

        data["ignore_admins"] = value

        AutoModConfigService.save(
            guild_id,
            data
        )

    @staticmethod
    def set_ignore_bots(
        guild_id: int,
        value: bool
    ):

        data = AutoModConfigService.load(
            guild_id
        )

        data["ignore_bots"] = value

        AutoModConfigService.save(
            guild_id,
            data
        )

    @staticmethod
    def add_ignored_channel(
        guild_id: int,
        channel_id: int
    ):

        data = AutoModConfigService.load(
            guild_id
        )

        channels = set(
            data.get(
                "ignored_channels",
                []
            )
        )

        channels.add(
            channel_id
        )

        data["ignored_channels"] = list(
            channels
        )

        AutoModConfigService.save(
            guild_id,
            data
        )

    @staticmethod
    def remove_ignored_channel(
        guild_id: int,
        channel_id: int
    ):

        data = AutoModConfigService.load(
            guild_id
        )

        channels = set(
            data.get(
                "ignored_channels",
                []
            )
        )

        channels.discard(
            channel_id
        )

        data["ignored_channels"] = list(
            channels
        )

        AutoModConfigService.save(
            guild_id,
            data
        )

    @staticmethod
    def add_ignored_role(
        guild_id: int,
        role_id: int
    ):

        data = AutoModConfigService.load(
            guild_id
        )

        roles = set(
            data.get(
                "ignored_roles",
                []
            )
        )

        roles.add(
            role_id
        )

        data["ignored_roles"] = list(
            roles
        )

        AutoModConfigService.save(
            guild_id,
            data
        )

    @staticmethod
    def remove_ignored_role(
        guild_id: int,
        role_id: int
    ):

        data = AutoModConfigService.load(
            guild_id
        )

        roles = set(
            data.get(
                "ignored_roles",
                []
            )
        )

        roles.discard(
            role_id
        )

        data["ignored_roles"] = list(
            roles
        )

        AutoModConfigService.save(
            guild_id,
            data
        )

    @staticmethod
    def add_ignored_user(
        guild_id: int,
        user_id: int
    ):

        data = AutoModConfigService.load(
            guild_id
        )

        users = set(
            data.get(
                "ignored_users",
                []
            )
        )

        users.add(
            user_id
        )

        data["ignored_users"] = list(
            users
        )

        AutoModConfigService.save(
            guild_id,
            data
        )

    @staticmethod
    def remove_ignored_user(
        guild_id: int,
        user_id: int
    ):

        data = AutoModConfigService.load(
            guild_id
        )

        users = set(
            data.get(
                "ignored_users",
                []
            )
        )

        users.discard(
            user_id
        )

        data["ignored_users"] = list(
            users
        )

        AutoModConfigService.save(
            guild_id,
            data
        )
