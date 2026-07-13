import discord


class OverrideView(discord.ui.View):

    def __init__(self):

        super().__init__(timeout=300)

        self.add_item(ChannelButton())
        self.add_item(RoleButton())
        self.add_item(UserButton())


class ChannelButton(discord.ui.Button):

    def __init__(self):

        super().__init__(
            label="📺 Kanał",
            style=discord.ButtonStyle.blurple
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await interaction.response.send_message(
            "🚧 Wybór kanału będzie dostępny za chwilę.",
            ephemeral=True
        )


class RoleButton(discord.ui.Button):

    def __init__(self):

        super().__init__(
            label="🎭 Rola",
            style=discord.ButtonStyle.green
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await interaction.response.send_message(
            "🚧 Wybór roli będzie dostępny za chwilę.",
            ephemeral=True
        )


class UserButton(discord.ui.Button):

    def __init__(self):

        super().__init__(
            label="👤 Użytkownik",
            style=discord.ButtonStyle.gray
        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await interaction.response.send_message(
            "🚧 Wybór użytkownika będzie dostępny za chwilę.",
            ephemeral=True
        )
