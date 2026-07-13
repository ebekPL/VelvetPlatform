from pathlib import Path
import json


class FileRepository:

    @staticmethod
    def save(path: Path, data: dict):

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )

    @staticmethod
    def load(path: Path):

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    @staticmethod
    def exists(path: Path):

        return path.exists()

    @staticmethod
    def delete(path: Path):

        path.unlink(missing_ok=True)
