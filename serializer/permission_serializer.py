import discord


class PermissionSerializer:

    @staticmethod
    def serialize(overwrites):

        data = []

        for target, overwrite in overwrites.items():

            if isinstance(target, discord.Role):
                target_type = "role"
            elif isinstance(target, discord.Member):
                target_type = "member"
            else:
                continue

            allow = []
            deny = []

            for perm, value in overwrite:

                if value is True:
                    allow.append(perm)

                elif value is False:
                    deny.append(perm)

            data.append({

                "target_type": target_type,

                "target_id": target.id,

                "target_name": target.name,

                "allow": allow,

                "deny": deny

            })

        return data
