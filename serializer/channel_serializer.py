import discord

from serializer.permission_serializer import PermissionSerializer


class ChannelSerializer:

    @staticmethod
    async def serialize(guild: discord.Guild):

        channels = []

        for channel in guild.channels:

            channels.append(
                await ChannelSerializer.serialize_channel(
                    channel
                )
            )

        return channels


    @staticmethod
    async def serialize_channel(channel):

        data = {

            "id": channel.id,

            "type": str(channel.type),

            "name": channel.name,

            "position": channel.position,

            "category": (
                channel.category.name
                if channel.category
                else None
            ),

            "permissions": PermissionSerializer.serialize(
                channel.overwrites
            ),

            "settings": {}

        }

        if isinstance(channel, discord.TextChannel):

            data["settings"] = {

                "topic": channel.topic,

                "slowmode": channel.slowmode_delay,

                "nsfw": channel.nsfw,

                "default_auto_archive_duration":
                    channel.default_auto_archive_duration

            }

        elif isinstance(channel, discord.VoiceChannel):

            data["settings"] = {

                "bitrate": channel.bitrate,

                "user_limit": channel.user_limit

            }

        elif isinstance(channel, discord.StageChannel):

            data["settings"] = {

                "bitrate": channel.bitrate,

                "user_limit": channel.user_limit

            }

        elif isinstance(channel, discord.ForumChannel):

            data["settings"] = {

                "topic": channel.topic,

                "nsfw": channel.nsfw,

                "default_auto_archive_duration":
                    channel.default_auto_archive_duration

            }

        return data
