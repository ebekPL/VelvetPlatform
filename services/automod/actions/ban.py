from services.automod.actions.base import BaseAction
from services.punishment_service import PunishmentService


class BanAction(BaseAction):

    async def execute(
        self,
        message,
        result
    ):

        await PunishmentService.execute(
            action="ban",
            member=message.author,
            reason=result.reason
        )
