from pathlib import Path
from datetime import datetime
import json
import uuid

BACKUP_DIR = Path("backups")


def initialize():
    BACKUP_DIR.mkdir(exist_ok=True)


def create_guild_folder(guild_id: int) -> Path:

    folder = BACKUP_DIR / str(guild_id)

    folder.mkdir(exist_ok=True)

    return folder

def generate_backup_name() -> str:

    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")


def generate_uuid() -> str:

    return str(uuid.uuid4())


def save_backup(folder: Path, filename: str, data: dict):

    path = folder / filename

    with open(path, "w", encoding="utf-8") as f:

        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )

    return path


def get_file_size(path: Path):

    return path.stat().st_size


def list_backups(folder: Path):

    return sorted(
        folder.glob("*.velvet"),
        reverse=True
    )
