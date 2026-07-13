import aiosqlite

DATABASE = "database/database.db"


class BackupRepository:

    @staticmethod
    async def add_backup(
        guild_id,
        guild_name,
        filename,
        created_by,
        created_at,
        file_size,
        version
    ):

        async with aiosqlite.connect(DATABASE) as db:

            await db.execute(
                """
                INSERT INTO backups(
                    guild_id,
                    guild_name,
                    filename,
                    created_by,
                    created_at,
                    file_size,
                    version
                )
                VALUES(?,?,?,?,?,?,?)
                """,
                (
                    guild_id,
                    guild_name,
                    filename,
                    created_by,
                    created_at,
                    file_size,
                    version
                )
            )

            await db.commit()

    @staticmethod
    async def delete_backup(
        guild_id,
        filename
    ):

        async with aiosqlite.connect(DATABASE) as db:

            await db.execute(
                """
                DELETE FROM backups
                WHERE guild_id = ?
                AND filename = ?
                """,
                (
                    guild_id,
                    filename
                )
            )

            await db.commit()

    @staticmethod
    async def get_backups(
        guild_id
    ):

        async with aiosqlite.connect(DATABASE) as db:

            db.row_factory = aiosqlite.Row

            cursor = await db.execute(
                """
                SELECT *
                FROM backups
                WHERE guild_id = ?
                ORDER BY created_at DESC
                """,
                (
                    guild_id,
                )
            )

            return await cursor.fetchall()

    @staticmethod
    async def get_latest_backup(
        guild_id
    ):

        async with aiosqlite.connect(DATABASE) as db:

            db.row_factory = aiosqlite.Row

            cursor = await db.execute(
                """
                SELECT *
                FROM backups
                WHERE guild_id = ?
                ORDER BY created_at DESC
                LIMIT 1
                """,
                (
                    guild_id,
                )
            )

            return await cursor.fetchone()

    @staticmethod
    async def count_backups(
        guild_id
    ):

        async with aiosqlite.connect(DATABASE) as db:

            cursor = await db.execute(
                """
                SELECT COUNT(*)
                FROM backups
                WHERE guild_id = ?
                """,
                (
                    guild_id,
                )
            )

            row = await cursor.fetchone()

            return row[0]

    @staticmethod
    async def backup_exists(
        guild_id,
        filename
    ):

        async with aiosqlite.connect(DATABASE) as db:

            cursor = await db.execute(
                """
                SELECT 1
                FROM backups
                WHERE guild_id = ?
                AND filename = ?
                LIMIT 1
                """,
                (
                    guild_id,
                    filename
                )
            )

            return await cursor.fetchone() is not None
