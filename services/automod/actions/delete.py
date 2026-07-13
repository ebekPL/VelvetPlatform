from services.automod.actions.base import BaseAction

from services.delete_service import DeleteService


class DeleteAction(BaseAction):

    async def execute(
        self,
        message,
        result
    ):

        await DeleteService.delete(
            message
        )
