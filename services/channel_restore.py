import discord

from services.permission_restore import PermissionRestore


class ChannelRestore:

    @staticmethod
    async def restore(
        guild: discord.Guild,
        channels: list,
        context
    ):

        existing = {
            channel.name: channel
            for channel in guild.channels
        }

        for channel_data in channels:

            print(f"[ChannelRestore] === {channel_data['name']} ({channel_data['type']}) ===")

            channel = existing.get(
                channel_data["name"]
            )

            if channel:

                print("[ChannelRestore] Kanał już istnieje")

                context.channel_map[
                    channel_data["id"]
                ] = channel

                continue

            category = None

            if channel_data["category"]:

                category = discord.utils.get(
                    guild.categories,
                    name=channel_data["category"]
                )

            print("[ChannelRestore] Building overwrites")

            overwrites = await PermissionRestore.build_overwrites(
                guild,
                channel_data["permissions"],
                context
            )

            print("[ChannelRestore] Overwrites OK")

            try:

                if channel_data["type"] == "text":

                    print("[ChannelRestore] Tworzę kanał tekstowy")

                    settings = channel_data["settings"]

                    channel = await guild.create_text_channel(
                        name=channel_data["name"],
                        category=category,
                        topic=settings.get("topic"),
                        slowmode_delay=settings.get("slowmode", 0),
                        nsfw=settings.get("nsfw", False),
                        overwrites=overwrites
                    )

                elif channel_data["type"] == "voice":

                    print("[ChannelRestore] Tworzę kanał głosowy")

                    settings = channel_data["settings"]

                    channel = await guild.create_voice_channel(
                        name=channel_data["name"],
                        category=category,
                        bitrate=settings.get("bitrate", 64000),
                        user_limit=settings.get("user_limit", 0),
                        overwrites=overwrites
                    )

                else:

                    print("[ChannelRestore] Pomijam typ:", channel_data["type"])
                    continue

                print("[ChannelRestore] Utworzono kanał")

                context.channel_map[
                    channel_data["id"]
                ] = channel

            except Exception as e:

                print(
                    f"[ChannelRestore] {channel_data['name']} -> {type(e).__name__}: {e}"
                )

        print("[ChannelRestore] KONIEC")
