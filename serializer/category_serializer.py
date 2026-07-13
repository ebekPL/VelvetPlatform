import discord

from serializer.permission_serializer import PermissionSerializer


class CategorySerializer:

    @staticmethod
    async def serialize(guild: discord.Guild):

        categories = []

        for category in guild.categories:

            categories.append({

                "id": category.id,

                "name": category.name,

                "position": category.position,

                "permissions": PermissionSerializer.serialize(
                    category.overwrites
                )

            })

        return categories
