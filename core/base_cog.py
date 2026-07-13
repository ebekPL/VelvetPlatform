from discord.ext import commands

from services.logger_service import Logger


class BaseCog(commands.Cog):

    def __init__(self, bot):

        self.bot = bot

        self.logger = Logger
