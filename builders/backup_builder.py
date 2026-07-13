from serializer.metadata_serializer import MetadataSerializer
from serializer.guild_serializer import GuildSerializer
from serializer.role_serializer import RoleSerializer
from serializer.channel_serializer import ChannelSerializer
from serializer.category_serializer import CategorySerializer
from serializer.emoji_serializer import EmojiSerializer
from serializer.sticker_serializer import StickerSerializer

class BackupBuilder:

    @staticmethod
    async def build(guild, author):

        return {

            "format": "VELVET",

            "version": "2.0.0",

            "metadata": MetadataSerializer.serialize(
                guild,
                author
            ),

            "guild": await GuildSerializer.serialize(
                guild
            ),

            "roles": await RoleSerializer.serialize(
                guild
            ),

            "categories": await CategorySerializer.serialize(
                guild
            ),

            "channels": await ChannelSerializer.serialize(
                guild
            ),

            "emojis": await EmojiSerializer.serialize(
                guild
            ),

            "stickers": await StickerSerializer.serialize(
                guild
            ),
        }
