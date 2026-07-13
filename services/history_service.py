from datetime import datetime

from services.database_service import DatabaseService
from services.moderator_service import ModeratorService


class HistoryService:

    @staticmethod
    def add(
        guild_id: int,
        user_id: int,
        moderator,
        action: str,
        reason: str,
        duration=None
    ):

        DatabaseService.execute(
            """
            INSERT INTO moderation_history
            (
                guild_id,
                user_id,
                moderator_id,
                action,
                reason,
                duration,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                guild_id,
                user_id,
                ModeratorService.get_id(
                    moderator
                ),
                action,
                reason,
                duration,
                datetime.utcnow().isoformat()
            )
        )

