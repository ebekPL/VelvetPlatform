import discord


class DetectorSelect(discord.ui.Select):

    def __init__(self):

        options = [

            discord.SelectOption(
                label="Flood",
                value="flood",
                emoji="🌊"
            ),

            discord.SelectOption(
                label="Spam",
                value="spam",
                emoji="📨"
            ),

            discord.SelectOption(
                label="Duplicate",
                value="duplicate",
                emoji="📄"
            ),

            discord.SelectOption(
                label="Links",
                value="links",
                emoji="🔗"
            ),

            discord.SelectOption(
                label="Invites",
                value="invites",
                emoji="📨"
            ),

            discord.SelectOption(
                label="Mentions",
                value="mentions",
                emoji="👥"
            ),

            discord.SelectOption(
                label="Caps",
                value="caps",
                emoji="🔠"
            ),

            discord.SelectOption(
                label="Emoji",
                value="emojis",
                emoji="😀"
            ),

            discord.SelectOption(
                label="Attachments",
                value="attachments",
                emoji="📎"
            ),

            discord.SelectOption(
                label="Profanity",
                value="profanity",
                emoji="🤬"
            ),

            discord.SelectOption(
                label="Scam",
                value="scam",
                emoji="🚨"
            )

        ]

        super().__init__(

            placeholder="Wybierz moduł AutoModa...",

            min_values=1,

            max_values=1,

            options=options

        )

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        detector = self.values[0]

        await interaction.response.send_message(

            f"Wybrano moduł **{detector}**.",

            ephemeral=True

        )
