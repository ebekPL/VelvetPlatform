import discord

from services.automod.config_service import AutoModConfigService


class OverrideService:

    @staticmethod
    def is_ignored(
        detector: str,
        message: discord.Message
    ) -> bool:

        config = AutoModConfigService.load(
            message.guild.id
        )

        overrides = config.get(
            "overrides",
            {}
        )

        settings = overrides.get(
            detector,
            {}
        )

        if message.channel.id in settings.get(
            "ignored_channels",
            []
        ):
            return True

        if message.author.id in settings.get(
            "ignored_users",
            []
        ):
            return True

        ignored_roles = set(
            settings.get(
                "ignored_roles",
                []
            )
        )

        return any(
            role.id in ignored_roles
            for role in message.author.roles
        )

    @staticmethod
    def add_channel(
        guild_id: int,
        detector: str,
        channel_id: int
    ):

        data = AutoModConfigService.load(
            guild_id
        )

        overrides = data.setdefault(
            "overrides",
            {}
        )

        module = overrides.setdefault(
            detector,
            {
                "ignored_channels": [],
                "ignored_roles": [],
                "ignored_users": []
            }
        )

        channels = set(
            module.get(
                "ignored_channels",
                []
            )
        )

        channels.add(channel_id)

        module["ignored_channels"] = list(channels)

        AutoModConfigService.save(
            guild_id,
            data
        )

    @staticmethod
    def remove_channel(
        guild_id: int,
        detector: str,
        channel_id: int
    ):

        data = AutoModConfigService.load(
            guild_id
        )

        overrides = data.get(
            "overrides",
            {}
        )

        module = overrides.get(
            detector
        )

        if module is None:
            return

        channels = set(
            module.get(
                "ignored_channels",
                []
            )
        )

        channels.discard(channel_id)

        module["ignored_channels"] = list(channels)

        AutoModConfigService.save(
            guild_id,
            data
        )
