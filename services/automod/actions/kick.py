from services.automod.actions.base import BaseAction
from services.punishment_service import PunishmentService


class KickAction(BaseAction):

    async def execute(
        self,
        message,
        result
    ):

        await PunishmentService.execute(
            action="kick",
            member=message.author,
            reason=result.reason
        )
