import asyncio

from utils.logger import logger


class BackupScheduler:

    def __init__(self, bot):

        self.bot = bot

        self.running = False

        self.interval = 86400

    async def start(self):

        if self.running:
            return

        self.running = True

        logger.info("Backup Scheduler started.")

        while self.running:

            try:

                await self.run()

            except Exception as e:

                logger.error(e)

            await asyncio.sleep(
                self.interval
            )

    async def stop(self):

        self.running = False

        logger.info(
            "Backup Scheduler stopped."
        )

    async def run(self):

        logger.info(
            "Automatic backup..."
        )

        # tutaj później wywołamy BackupBuilder
