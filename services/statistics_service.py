from services.database_service import DatabaseService


class StatisticsService:

    @staticmethod
    def ensure(
        guild_id: int,
        moderator_id: int
    ):

        DatabaseService.execute(
            """
            INSERT OR IGNORE INTO statistics
            (
                guild_id,
                moderator_id
            )
            VALUES (?, ?)
            """,
            (
                guild_id,
                moderator_id
            )
        )

    @staticmethod
    def increment(
        guild_id: int,
        moderator_id: int,
        column: str
    ):

        allowed = {
            "bans",
            "kicks",
            "timeouts",
            "warns"
        }

        if column not in allowed:
            raise ValueError(
                f"Niepoprawna kolumna: {column}"
            )

        StatisticsService.ensure(
            guild_id,
            moderator_id
        )

        DatabaseService.execute(
            f"""
            UPDATE statistics
            SET {column} = {column} + 1
            WHERE guild_id = ?
            AND moderator_id = ?
            """,
            (
                guild_id,
                moderator_id
            )
        )

    @staticmethod
    def get(
        guild_id: int,
        moderator_id: int
    ):

        StatisticsService.ensure(
            guild_id,
            moderator_id
        )

        return DatabaseService.fetchone(
            """
            SELECT *
            FROM statistics
            WHERE guild_id = ?
            AND moderator_id = ?
            """,
            (
                guild_id,
                moderator_id
            )
        )

    @staticmethod
    def reset(
        guild_id: int,
        moderator_id: int
    ):

        DatabaseService.execute(
            """
            UPDATE statistics
            SET
                bans = 0,
                kicks = 0,
                timeouts = 0,
                warns = 0
            WHERE guild_id = ?
            AND moderator_id = ?
            """,
            (
                guild_id,
                moderator_id
            )
        )

