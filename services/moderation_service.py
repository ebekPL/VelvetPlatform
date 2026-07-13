import discord

from datetime import timedelta

from services.logger_service import Logger
from services.history_service import HistoryService
from services.case_service import CaseService
from services.moderator_service import ModeratorService


class ModerationService:

    @staticmethod
    async def ban(
        guild: discord.Guild,
        member: discord.Member,
        moderator,
        reason: str | None = None,
        delete_days: int = 0
    ):

        await guild.ban(
            member,
            reason=reason,
            delete_message_days=delete_days
        )

        case_id = CaseService.create(
            guild_id=guild.id,
            user_id=member.id,
            moderator=moderator,
            action="ban",
            reason=reason or "Brak powodu",
            duration=None
        )

        HistoryService.add(
            guild_id=guild.id,
            user_id=member.id,
            moderator=moderator,
            action="ban",
            reason=reason or "Brak powodu",
            duration=None
        )

        Logger.success(
            f"[Case #{case_id}] "
            f"{ModeratorService.get_name(moderator)} "
            f"zbanował {member}"
        )

    @staticmethod
    async def kick(
        member: discord.Member,
        moderator,
        reason: str | None = None
    ):

        await member.kick(
            reason=reason
        )

        case_id = CaseService.create(
            guild_id=member.guild.id,
            user_id=member.id,
            moderator=moderator,
            action="kick",
            reason=reason or "Brak powodu",
            duration=None
        )

        HistoryService.add(
            guild_id=member.guild.id,
            user_id=member.id,
            moderator=moderator,
            action="kick",
            reason=reason or "Brak powodu",
            duration=None
        )

        Logger.success(
            f"[Case #{case_id}] "
            f"{ModeratorService.get_name(moderator)} "
            f"wyrzucił {member}"
        )

    @staticmethod
    async def timeout(
        member: discord.Member,
        moderator,
        minutes: int,
        reason: str | None = None
    ):

        await member.timeout(
            timedelta(minutes=minutes),
            reason=reason
        )

        case_id = CaseService.create(
            guild_id=member.guild.id,
            user_id=member.id,
            moderator=moderator,
            action="timeout",
            reason=reason or "Brak powodu",
            duration=minutes
        )

        HistoryService.add(
            guild_id=member.guild.id,
            user_id=member.id,
            moderator=moderator,
            action="timeout",
            reason=reason or "Brak powodu",
            duration=minutes
        )

        Logger.success(
            f"[Case #{case_id}] "
            f"{ModeratorService.get_name(moderator)} "
            f"nadał timeout {member}"
        )

    @staticmethod
    async def untimeout(
        member: discord.Member,
        moderator
    ):

        await member.timeout(None)

        case_id = CaseService.create(
            guild_id=member.guild.id,
            user_id=member.id,
            moderator=moderator,
            action="untimeout",
            reason="Usunięto timeout",
            duration=None
        )

        HistoryService.add(
            guild_id=member.guild.id,
            user_id=member.id,
            moderator=moderator,
            action="untimeout",
            reason="Usunięto timeout",
            duration=None
        )

        Logger.success(
            f"[Case #{case_id}] "
            f"{ModeratorService.get_name(moderator)} "
            f"usunął timeout {member}"
        )
