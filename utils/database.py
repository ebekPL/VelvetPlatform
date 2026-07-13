import aiosqlite

DATABASE = "database/database.db"


async def initialize():

    async with aiosqlite.connect(DATABASE) as db:

        await db.execute("""
        CREATE TABLE IF NOT EXISTS backups(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            guild_id INTEGER,

            guild_name TEXT,

            filename TEXT,

            created_by INTEGER,

            created_at TEXT,

            file_size INTEGER,

            version TEXT

        )
        """)

        await db.commit()
