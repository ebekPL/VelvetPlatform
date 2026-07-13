import os

from services.logger_service import Logger


class CogLoader:

    @staticmethod
    async def load(bot):

        for root, dirs, files in os.walk("cogs"):

            dirs[:] = [
                d
                for d in dirs
                if d != "__pycache__"
            ]

            for file in files:

                if file.startswith("__"):
                    continue

                if not file.endswith(".py"):
                    continue

                extension = (
                    os.path.join(root, file)
                    .replace(os.sep, ".")
                )[:-3]

                try:

                    await bot.load_extension(
                        extension
                    )

                    Logger.info(
                        f"Załadowano {extension}"
                    )

                except Exception as e:

                    Logger.error(
                        f"{extension}: {e}"
                    )
