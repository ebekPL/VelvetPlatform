import discord


class RoleSerializer:

    @staticmethod
    async def serialize(guild: discord.Guild):

        roles = []

        for role in guild.roles:

            role_data = {

                "id": role.id,

                "name": role.name,

                "position": role.position,

                "color": role.color.value,

                "permissions": role.permissions.value,

                "mentionable": role.mentionable,

                "hoist": role.hoist,

                "managed": role.managed,

                "is_default": role.is_default(),

                "unicode_emoji": role.unicode_emoji,

                "icon": None

            }

            try:

                if role.icon:

                    role_data["icon"] = role.icon.url

            except Exception:
                pass

            roles.append(role_data)

        return roles
