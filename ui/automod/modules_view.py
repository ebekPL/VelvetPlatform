import discord

from ui.core.base_view import BaseView
from ui.core.view_manager import ViewManager

from ui.automod.screens import AutoModScreens
from ui.automod.module_view import ModuleView


class ModulesView(BaseView):

    MODULES = [
        ("🌊", "Flood"),
        ("💬", "Spam"),
        ("📄", "Duplicate"),
        ("🔗", "Links"),
        ("📨", "Invites"),
        ("🔠", "Caps"),
        ("👥", "Mentions"),
        ("😀", "Emojis"),
        ("📎", "Attachments")
    ]

    def __init__(
        self,
        guild: discord.Guild
    ):

        super().__init__(
            home_callback=self.go_home
        )

        self.guild = guild

        for emoji, name in self.MODULES:

            self.add_item(
                ModuleButton(
                    guild,
                    emoji,
                    name
                )
            )

    async def go_home(
        self,
        interaction: discord.Interaction
    ):

        from ui.automod.main_view import AutoModMainView

        await ViewManager.show(
            interaction,
            embed=AutoModScreens.dashboard(),
            view=AutoModMainView()
        )


class ModuleButton(discord.ui.Button):

    def __init__(
        self,
        guild: discord.Guild,
        emoji: str,
        module: str
    ):

        self.guild = guild
        self.module = module

        super().__init__(
            label=module,
            emoji=emoji,
            style=discord.ButtonStyle.secondary
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await ViewManager.show(

            interaction,

            embed=ModuleView.build_embed(
                self.guild,
                self.module
            ),

            view=ModuleView(
                self.guild,
                self.module
            )

        )
