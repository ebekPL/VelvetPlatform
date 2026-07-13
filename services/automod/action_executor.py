from services.automod.action_registry import ActionRegistry
from services.automod_log_service import AutoModLogService


class AutoModActionExecutor:

    def __init__(self):

        self.actions = ActionRegistry.get()

    async def execute(
        self,
        message,
        result
    ):

        action = self.actions.get(
            result.action
        )

        if action is None:
            return

        await action.execute(
            message,
            result
        )

        await AutoModLogService.log(
            message,
            result
        )
