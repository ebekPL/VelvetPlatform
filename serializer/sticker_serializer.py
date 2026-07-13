import base64


class StickerSerializer:

    @staticmethod
    async def serialize(guild):

        stickers = []

        for sticker in guild.stickers:

            try:

                image = await sticker.read()

                stickers.append({
                    "id": sticker.id,
                    "name": sticker.name,
                    "description": sticker.description,
                    "emoji": sticker.emoji,
                    "image": base64.b64encode(image).decode("utf-8")
                })

            except Exception as e:

                print(f"[StickerSerializer] {sticker.name}: {e}")

        return stickers
