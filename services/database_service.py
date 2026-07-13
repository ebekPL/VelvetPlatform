import sqlite3
from pathlib import Path


class DatabaseService:

    DB_PATH = Path("database/sqlite/velvet.db")

    @classmethod
    def connect(cls):

        cls.DB_PATH.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        connection = sqlite3.connect(
            cls.DB_PATH
        )

        connection.row_factory = sqlite3.Row

        return connection

    @classmethod
    def execute(
        cls,
        query: str,
        params: tuple = ()
    ):

        with cls.connect() as db:

            cursor = db.cursor()

            cursor.execute(
                query,
                params
            )

            db.commit()

    @classmethod
    def fetchone(
        cls,
        query: str,
        params: tuple = ()
    ):

        with cls.connect() as db:

            cursor = db.cursor()

            cursor.execute(
                query,
                params
            )

            return cursor.fetchone()

    @classmethod
    def fetchall(
        cls,
        query: str,
        params: tuple = ()
    ):

        with cls.connect() as db:

            cursor = db.cursor()

            cursor.execute(
                query,
                params
            )

            return cursor.fetchall()
