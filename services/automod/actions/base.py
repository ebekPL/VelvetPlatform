from abc import ABC
from abc import abstractmethod

import discord


class BaseAction(ABC):

    @abstractmethod
    async def execute(
        self,
        message: discord.Message,
        result
    ):
        ...
