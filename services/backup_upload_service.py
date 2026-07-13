from pathlib import Path
import shutil


class BackupUploadService:

    @staticmethod
    def save(
        guild,
        source_path
    ):

        folder = Path("backups") / str(guild.id)

        folder.mkdir(
            parents=True,
            exist_ok=True
        )

        destination = folder / source_path.name

        shutil.copy2(
            source_path,
            destination
        )

        return destination
