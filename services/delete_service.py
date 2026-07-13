import discord

from services.logger_service import Logger


class DeleteService:

    @staticmethod
    async def delete(
        message: discord.Message
    ):

        try:

            await message.delete()

            Logger.success(
                f"[AutoMod] Usunięto wiadomość {message.id}"
            )

            return True

        except discord.Forbidden:

            Logger.error(
                "[AutoMod] Brak uprawnień."
            )

        except discord.HTTPException as e:

            Logger.error(
                str(e)
            )

        return False
