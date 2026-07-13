import base64
import discord


class EmojiRestore:

    @staticmethod
    async def restore(
        guild: discord.Guild,
        emojis: list
    ):

        existing = {
            emoji.name: emoji
            for emoji in guild.emojis
        }

        for emoji_data in emojis:

            if emoji_data["name"] in existing:
                continue

            try:

                image = base64.b64decode(
                    emoji_data["image"]
                )

                await guild.create_custom_emoji(
                    name=emoji_data["name"],
                    image=image
                )

            except Exception as e:

                print(
                    f"[EmojiRestore] {emoji_data['name']} -> {e}"
                )
