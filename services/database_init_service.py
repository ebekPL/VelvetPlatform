from services.database_service import DatabaseService
from services.logger_service import Logger


class DatabaseInitService:

    @classmethod
    def initialize(cls):

        Logger.info("Inicjalizacja bazy danych SQLite...")

        DatabaseService.execute(
            """
            CREATE TABLE IF NOT EXISTS moderation_history (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                guild_id INTEGER NOT NULL,

                user_id INTEGER NOT NULL,

                moderator_id INTEGER NOT NULL,

                action TEXT NOT NULL,

                reason TEXT,

                duration INTEGER,

                created_at TEXT NOT NULL

            )
            """
        )

        DatabaseService.execute(
            """
            CREATE TABLE IF NOT EXISTS warnings (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                guild_id INTEGER NOT NULL,

                user_id INTEGER NOT NULL,

                moderator_id INTEGER NOT NULL,

                reason TEXT NOT NULL,

                created_at TEXT NOT NULL

            )
            """
        )

        DatabaseService.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                guild_id INTEGER NOT NULL,

                user_id INTEGER NOT NULL,

                moderator_id INTEGER NOT NULL,

                note TEXT NOT NULL,

                created_at TEXT NOT NULL

            )
            """
        )

        DatabaseService.execute(
            """
            CREATE TABLE IF NOT EXISTS automod_events (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                guild_id INTEGER NOT NULL,

                user_id INTEGER NOT NULL,

                module TEXT NOT NULL,

                message TEXT,

                created_at TEXT NOT NULL

            )
            """
        )

        DatabaseService.execute(
            """
            CREATE TABLE IF NOT EXISTS statistics (

                guild_id INTEGER PRIMARY KEY,

                bans INTEGER DEFAULT 0,

                kicks INTEGER DEFAULT 0,

                timeouts INTEGER DEFAULT 0,

                warnings INTEGER DEFAULT 0

            )
            """
        )

        Logger.success(
            "Baza danych została zainicjalizowana."
        )
