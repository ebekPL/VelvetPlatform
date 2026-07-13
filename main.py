import os
import asyncio

import discord
from dotenv import load_dotenv

from core.bot import bot
from core.startup import Startup
from core.cog_loader import CogLoader
from core.kernel.kernel import VelvetKernel

from services.logger_service import Logger
from services.error_handler import ErrorHandler

load_dotenv()

TOKEN = os.getenv("TOKEN")


@bot.tree.error
async def on_app_command_error(
    interaction: discord.Interaction,
    error: Exception
):
    await ErrorHandler.handle(
        interaction,
        error
    )


@bot.event
async def on_ready():

    Logger.success(
        f"Zalogowano jako {bot.user}"
    )

    Logger.info(
        f"Serwerów: {len(bot.guilds)}"
    )

    synced = await bot.tree.sync()

    Logger.success(
        f"Załadowano {len(synced)} komend."
    )


async def main():

    async with bot:

        await Startup.initialize()

        await VelvetKernel.boot()

        await CogLoader.load(bot)

        await bot.start(TOKEN)


asyncio.run(main())
