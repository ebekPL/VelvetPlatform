import json


class BackupReaderService:

    @staticmethod
    def read(path):

        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
