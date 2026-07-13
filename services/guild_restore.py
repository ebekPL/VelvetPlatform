import base64
import discord


class GuildRestore:

    @staticmethod
    async def restore(guild: discord.Guild, data: dict):

        # Nazwa
        try:
            await guild.edit(name=data["name"])
        except Exception as e:
            print(f"Nazwa: {e}")

        # Ikona
        try:
            if data["icon"]:
                await guild.edit(
                    icon=base64.b64decode(data["icon"])
                )
        except Exception as e:
            print(f"Ikona: {e}")

        # Opis
        try:
            await guild.edit(
                description=data["description"]
            )
        except Exception as e:
            print(f"Opis: {e}")
