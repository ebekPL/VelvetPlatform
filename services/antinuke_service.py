import discord

from services.antinuke_config_service import AntiNukeConfigService
from services.antinuke_counter_service import AntiNukeCounterService
from services.antinuke_punishment_service import AntiNukePunishmentService
from services.antinuke_log_service import AntiNukeLogService


class AntiNukeService:

    @staticmethod
    async def check(
        guild: discord.Guild,
        user: discord.Member,
        action: str
    ):

        if user is None:
            return False

        # Właściciel serwera
        if user.id == guild.owner_id:
            return False

        # Bot
        if user.bot:
            return False

        config = AntiNukeConfigService.load(
            guild.id
        )

        if not config["enabled"]:
            return False

        if user.id in config["whitelist"]:
            return False

        key = f"{action}_limit"

        if key not in config:
            return False

        count = AntiNukeCounterService.add(
            guild.id,
            user.id,
            action
        )

        if count < config[key]:
            return False

        await AntiNukeLogService.detected(
            guild=guild,
            member=user,
            action=action,
            punishment=config["punishment"],
            count=count,
            limit=config[key]
        )

        await AntiNukePunishmentService.execute(
            guild,
            user,
            config["punishment"]
        )

        return True
