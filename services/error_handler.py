import traceback

import discord

from services.logger_service import Logger
from services.embed_service import EmbedService
from services.colors import ERROR


class ErrorHandler:

    @staticmethod
    async def handle(
        interaction: discord.Interaction,
        error: Exception
    ):

        Logger.error(
            f"{type(error).__name__}: {error}"
        )

        traceback.print_exc()

        embed = EmbedService.create(
            "❌ Wystąpił błąd",
            ERROR
        )

        embed.description = (
            "Podczas wykonywania komendy wystąpił nieoczekiwany błąd.\n\n"
            f"`{type(error).__name__}`"
        )

        try:

            if interaction.response.is_done():

                await interaction.followup.send(
                    embed=embed,
                    ephemeral=True
                )

            else:

                await interaction.response.send_message(
                    embed=embed,
                    ephemeral=True
                )

        except Exception:

            Logger.error(
                "Nie udało się wysłać embeda błędu."
            )
