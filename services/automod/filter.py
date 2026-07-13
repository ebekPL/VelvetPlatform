import discord

from services.automod.config_service import AutoModConfigService


class AutoModFilter:

    @staticmethod
    async def should_process(
        message: discord.Message
    ) -> bool:

        if message.guild is None:
            return False

        config = AutoModConfigService.load(
            message.guild.id
        )

        if (
            config.get("ignore_bots", True)
            and message.author.bot
        ):
            return False

        if not isinstance(
            message.author,
            discord.Member
        ):
            return False

        if (
            config.get("ignore_admins", True)
            and message.author.guild_permissions.administrator
        ):
            return False

        if (
            message.channel.id
            in config.get(
                "ignored_channels",
                []
            )
        ):
            return False

        if (
            message.author.id
            in config.get(
                "ignored_users",
                []
            )
        ):
            return False

        ignored_roles = set(
            config.get(
                "ignored_roles",
                []
            )
        )

        if any(
            role.id in ignored_roles
            for role in message.author.roles
        ):
            return False

        return True
