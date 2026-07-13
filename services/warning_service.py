from datetime import datetime

from services.database_service import DatabaseService


class WarningService:

    @staticmethod
    def add(
        guild_id: int,
        user_id: int,
        moderator_id: int,
        reason: str
    ):

        DatabaseService.execute(
            """
            INSERT INTO warnings
            (
                guild_id,
                user_id,
                moderator_id,
                reason,
                created_at
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                guild_id,
                user_id,
                moderator_id,
                reason,
                datetime.utcnow().isoformat()
            )
        )

    @staticmethod
    def get(
        guild_id: int,
        user_id: int
    ):

        return DatabaseService.fetchall(
            """
            SELECT *
            FROM warnings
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
    def delete(
        warning_id: int
    ):

        DatabaseService.execute(
            """
            DELETE FROM warnings
            WHERE id = ?
            """,
            (
                warning_id,
            )
        )

    @staticmethod
    def clear(
        guild_id: int,
        user_id: int
    ):

        DatabaseService.execute(
            """
            DELETE FROM warnings
            WHERE guild_id = ?
            AND user_id = ?
            """,
            (
                guild_id,
                user_id
            )
        )

    @staticmethod
    def count(
        guild_id: int,
        user_id: int
    ):

        row = DatabaseService.fetchone(
            """
            SELECT COUNT(*)
            FROM warnings
            WHERE guild_id = ?
            AND user_id = ?
            """,
            (
                guild_id,
                user_id
            )
        )

        return row[0] if row else 0

