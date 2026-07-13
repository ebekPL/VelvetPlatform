import discord

from ui.automod.screens import AutoModScreens


class AutoModDashboard:

    @staticmethod
    def embed() -> discord.Embed:

        return AutoModScreens.dashboard()

    @staticmethod
    def view():

        from ui.automod.main_view import AutoModMainView

        return AutoModMainView()
