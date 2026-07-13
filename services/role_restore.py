import discord


class RoleRestore:

    @staticmethod
    async def restore(
        guild: discord.Guild,
        roles: list
    ):

        role_map = {}

        existing = {
            role.name: role
            for role in guild.roles
        }

        for role_data in roles:

            if role_data["is_default"]:
                role_map[role_data["id"]] = guild.default_role
                continue

            role = existing.get(role_data["name"])

            if role is None:

                try:
                    role = await guild.create_role(
                        name=role_data["name"],
                        permissions=discord.Permissions(
                            role_data["permissions"]
                        ),
                        colour=discord.Colour(
                            role_data["color"]
                        ),
                        hoist=role_data["hoist"],
                        mentionable=role_data["mentionable"]
                    )

                except Exception as e:
                    print(e)
                    continue

            role_map[role_data["id"]] = role

        return role_map
