from utils.database import initialize
from utils.files import initialize as initialize_files

from services.database_init_service import DatabaseInitService
from services.logger_service import Logger


class Startup:

    @staticmethod
    async def initialize():

        Logger.info(
            "Uruchamianie Velvet Manager..."
        )

        await initialize()

        initialize_files()

        DatabaseInitService.initialize()
