from datetime import datetime

from services.database_service import DatabaseService
from services.moderator_service import ModeratorService


class CaseService:

    @staticmethod
    def create(
        guild_id: int,
        user_id: int,
        moderator,
        action: str,
        reason: str,
        duration: int | None = None
    ):

        DatabaseService.execute(
            """
            INSERT INTO cases
            (
                guild_id,
                user_id,
                moderator_id,
                action,
                reason,
                duration,
                active,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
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
                1,
                datetime.utcnow().isoformat()
            )
        )

        row = DatabaseService.fetchone(
            """
            SELECT last_insert_rowid()
            """
        )

        return row[0]

    @staticmethod
    def get(
        case_id: int
    ):

        return DatabaseService.fetchone(
            """
            SELECT *
            FROM cases
            WHERE id = ?
            """,
            (
                case_id,
            )
        )

    @staticmethod
    def get_cases(
        guild_id: int,
        user_id: int
    ):

        return DatabaseService.fetchall(
            """
            SELECT *
            FROM cases
            WHERE guild_id = ?
            AND user_id = ?
            ORDER BY id DESC
            """,
            (
                guild_id,
                user_id
            )
        )

    @staticmethod
    def exists(
        case_id: int
    ):

        row = DatabaseService.fetchone(
            """
            SELECT id
            FROM cases
            WHERE id = ?
            """,
            (
                case_id,
            )
        )

        return row is not None

    @staticmethod
    def close(
        case_id: int
    ):

        DatabaseService.execute(
            """
            UPDATE cases
            SET active = 0
            WHERE id = ?
            """,
            (
                case_id,
            )
        )

    @staticmethod
    def edit_reason(
        case_id: int,
        reason: str
    ):

        DatabaseService.execute(
            """
            UPDATE cases
            SET reason = ?
            WHERE id = ?
            """,
            (
                reason,
                case_id
            )
        )
