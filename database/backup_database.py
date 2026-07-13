import sqlite3


class BackupDatabase:

    def __init__(self):

        self.connection = sqlite3.connect(
            "velvet.db"
        )

        self.cursor = self.connection.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS backups(

            uuid TEXT PRIMARY KEY,

            guild_id INTEGER,

            guild_name TEXT,

            created_at TEXT,

            version TEXT,

            path TEXT,

            size INTEGER

        )
        """)

        self.connection.commit()

    def add(
        self,
        uuid,
        guild_id,
        guild_name,
        created_at,
        version,
        path,
        size
    ):

        self.cursor.execute("""

        INSERT OR REPLACE INTO backups

        VALUES(?,?,?,?,?,?,?)

        """, (

            uuid,

            guild_id,

            guild_name,

            created_at,

            version,

            path,

            size

        ))

        self.connection.commit()
