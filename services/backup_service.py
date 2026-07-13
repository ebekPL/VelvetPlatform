from builders.backup_builder import BackupBuilder

from repositories.file_repository import FileRepository
from repositories.backup_repository import BackupRepository

from utils.files import (
    create_guild_folder,
    generate_backup_name,
    get_file_size
)

from services.logger_service import Logger


class BackupService:

    @staticmethod
    async def create_backup(
        guild,
        author
    ):

        if guild is None:
            raise ValueError("Guild cannot be None.")

        if author is None:
            raise ValueError("Author cannot be None.")

        Logger.info(
            f"Tworzenie backupu serwera '{guild.name}'..."
        )

        backup = await BackupBuilder.build(
            guild,
            author
        )

        folder = create_guild_folder(
            guild.id
        )

        filename = (
            generate_backup_name()
            + ".velvet"
        )

        path = folder / filename

        FileRepository.save(
            path,
            backup
        )

        await BackupRepository.add_backup(
            guild.id,
            guild.name,
            filename,
            author.id,
            backup["metadata"]["created_at"],
            get_file_size(path),
            backup["version"]
        )

        Logger.success(
            f"Backup zapisany jako {filename}"
        )

        return path
