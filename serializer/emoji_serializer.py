import base64


class EmojiSerializer:

    @staticmethod
    async def serialize(guild):

        emojis = []

        for emoji in guild.emojis:

            try:
                image = await emoji.read()

                emojis.append({
                    "id": emoji.id,
                    "name": emoji.name,
                    "animated": emoji.animated,
                    "image": base64.b64encode(image).decode("utf-8")
                })

            except Exception as e:
                print(f"[EmojiSerializer] {emoji.name}: {e}")

        return emojis
