import json
from pathlib import Path


class JsonConfigService:

    @staticmethod
    def load_file(
        path: Path,
        default: dict
    ):

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if not path.exists():

            with open(
                path,
                "w",
                encoding="utf-8"
            ) as f:

                json.dump(
                    default,
                    f,
                    indent=4,
                    ensure_ascii=False
                )

            return default.copy()

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    @staticmethod
    def save_file(
        path: Path,
        data: dict
    ):

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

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
