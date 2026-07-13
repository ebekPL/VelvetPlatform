from services.automod.enums import AutoModAction

from services.automod.actions.delete import DeleteAction
from services.automod.actions.warn import WarnAction
from services.automod.actions.timeout import TimeoutAction
from services.automod.actions.kick import KickAction
from services.automod.actions.ban import BanAction


class ActionRegistry:

    @staticmethod
    def get():

        return {

            AutoModAction.DELETE: DeleteAction(),

            AutoModAction.WARN: WarnAction(),

            AutoModAction.TIMEOUT: TimeoutAction(),

            AutoModAction.KICK: KickAction(),

            AutoModAction.BAN: BanAction()

        }
