import discord

from services.logs_config_service import LogsConfigService


class LogService:

    @staticmethod
    async def send(
        guild: discord.Guild,
        embed: discord.Embed = None,
        content: str = None,
        files: list[discord.File] | None = None
    ):

        data = LogsConfigService.load(
            guild.id
        )

        if not data["enabled"]:
            return

        channel_id = data["channel"]

        if channel_id is None:
            return

        channel = guild.get_channel(
            channel_id
        )

        if channel is None:
            return

        await channel.send(
            content=content,
            embed=embed,
            files=files or []
        )

    @staticmethod
    async def send_event(
        guild: discord.Guild,
        event: str,
        embed: discord.Embed = None,
        content: str = None,
        files: list[discord.File] | None = None
    ):

        if not LogsConfigService.event_enabled(
            guild.id,
            event
        ):
            return

        await LogService.send(
            guild=guild,
            embed=embed,
            content=content,
            files=files
        )
