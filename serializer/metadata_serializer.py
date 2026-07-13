from datetime import datetime
from utils.files import generate_uuid


class MetadataSerializer:

    VERSION = "2.0.0"

    @staticmethod
    def serialize(guild, author):

        return {

            "uuid": generate_uuid(),

            "created_at": datetime.utcnow().isoformat(),

            "guild_id": guild.id,

            "guild_name": guild.name,

            "created_by": author.id,

            "discord_version": "2.x"

        }
