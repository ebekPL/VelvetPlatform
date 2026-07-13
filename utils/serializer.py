import discord
from datetime import datetime
from utils.files import generate_uuid


class Serializer:

    VERSION = "2.0"

    @staticmethod
    async def serialize(guild: discord.Guild, author: discord.Member):

        backup = {

            "format": "VELVET",

            "version": Serializer.VERSION,

            "metadata": {

                "uuid": generate_uuid(),

                "created_at": datetime.utcnow().isoformat(),

import discord
from datetime import datetime

from utils.files import generate_uuid


class Serializer:

    VERSION = "2.0.0"

    @staticmethod
    async def serialize(
        guild: discord.Guild,
        author: discord.Member
    ):

        backup = {

            "format": "VELVET",

            "version": Serializer.VERSION,

            "metadata": Serializer.serialize_metadata(
                guild,
                author
            ),

            "guild": await Serializer.serialize_guild(
                guild
            ),

            "roles": await Serializer.serialize_roles(
                guild
            ),

            "categories": await Serializer.serialize_categories(
                guild
            ),

            "channels": await Serializer.serialize_channels(
                guild
            )

        }

        return backup


    @staticmethod
    def serialize_metadata(guild, author):

        return {

            "uuid": generate_uuid(),

            "created_at": datetime.utcnow().isoformat(),

            "guild_id": guild.id,

            "guild_name": guild.name,

            "created_by": author.id

        }


    @staticmethod
    async def serialize_guild(guild):

        return {

            "id": guild.id,

            "name": guild.name

        }


    @staticmethod
    async def serialize_roles(guild):

        return []


    @staticmethod
    async def serialize_categories(guild):

        return []


    @staticmethod
    async def serialize_channels(guild):

        return []                "guild_id": guild.id,

                "guild_name": guild.name,

                "created_by": author.id

            },

            "guild": {},

            "roles": [],

            "categories": [],

            "channels": []

        }

        return backup
