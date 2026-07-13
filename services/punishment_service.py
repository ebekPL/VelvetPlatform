import discord

from services.system_moderator import SYSTEM_MODERATOR

from services.warning_service import WarningService
from services.moderation_service import ModerationService


class PunishmentService:

    @staticmethod
    async def execute(
        action: str,
        member: discord.Member,
        reason: str,
        duration: int | None = None,
        moderator=None
    ):

        moderator = moderator or SYSTEM_MODERATOR

        action = action.lower()

        if action == "warn":

            WarningService.add(
                guild_id=member.guild.id,
                user_id=member.id,
                moderator=moderator,
                reason=reason
            )

            return

        if action == "timeout":

            await ModerationService.timeout(
                member=member,
                moderator=moderator,
                minutes=duration or 10,
                reason=reason
            )

            return

        if action == "kick":

            await ModerationService.kick(
                member=member,
                moderator=moderator,
                reason=reason
            )

            return

        if action == "ban":

            await ModerationService.ban(
                guild=member.guild,
                member=member,
                moderator=moderator,
                reason=reason
            )

            return
