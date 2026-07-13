import discord


class ChannelSelect(discord.ui.ChannelSelect):

    def __init__(
        self,
        callback
    ):

        super().__init__(
            channel_types=[
                discord.ChannelType.text
            ],
            placeholder="📢 Wybierz kanał...",
            min_values=1,
            max_values=1
        )

        self._callback = callback

    async def callback(
        self,
        interaction: discord.Interaction
    ):

        await self._callback(
            interaction,
            self.values[0]
        )
