import io
import base64
import discord


class StickerRestore:

    @staticmethod
    async def restore(
        guild: discord.Guild,
        stickers: list
    ):

        existing = {
            sticker.name: sticker
            for sticker in guild.stickers
        }

        for sticker_data in stickers:

            if sticker_data["name"] in existing:
                continue

            try:

                image = base64.b64decode(
                    sticker_data["image"]
                )

                await guild.create_sticker(
                    name=sticker_data["name"],
                    description=sticker_data["description"] or "",
                    emoji=sticker_data["emoji"] or "😀",
                    file=discord.File(
                        io.BytesIO(image),
                    filename=f"{sticker_data['name']}.png"
                    )
                )

            except Exception as e:

                print(
                    f"[StickerRestore] {sticker_data['name']} -> {e}"
                )
