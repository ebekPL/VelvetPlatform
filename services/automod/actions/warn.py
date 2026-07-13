from services.automod.actions.base import BaseAction
from services.punishment_service import PunishmentService


class WarnAction(BaseAction):

    async def execute(
        self,
        message,
        result
    ):

        await PunishmentService.execute(
            action="warn",
            member=message.author,
            reason=result.reason,
            duration=result.duration
        )
