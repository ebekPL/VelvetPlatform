from database.backup_database import BackupDatabase


class BackupStatsService:

    @staticmethod
    def get():

        db = BackupDatabase()

        db.cursor.execute(
            "SELECT COUNT(*) FROM backups"
        )

        total = db.cursor.fetchone()[0]

        db.cursor.execute(
            "SELECT SUM(size) FROM backups"
        )

        size = db.cursor.fetchone()[0]

        if size is None:
            size = 0

        db.cursor.execute(
            "SELECT COUNT(DISTINCT guild_id) FROM backups"
        )

        guilds = db.cursor.fetchone()[0]

        return {

            "total": total,

            "size": size,

            "guilds": guilds

        }
