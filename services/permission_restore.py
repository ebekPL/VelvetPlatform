import discord


class PermissionRestore:

    @staticmethod
    async def build_overwrites(
        guild: discord.Guild,
        permissions: list,
        context
    ):

        print(f"[PermissionRestore] Permissions: {len(permissions)}")

        overwrites = {}

        for i, permission in enumerate(permissions, 1):

            print(f"[PermissionRestore] #{i}: {permission}")

            target = None

            if permission["target_type"] == "role":
                target = context.role_map.get(
                    permission["target_id"]
                )

            if target is None:
                print("[PermissionRestore] Target nie istnieje")
                continue

            overwrite = discord.PermissionOverwrite()

            for perm in permission["allow"]:
                setattr(overwrite, perm, True)

            for perm in permission["deny"]:
                setattr(overwrite, perm, False)

            overwrites[target] = overwrite

        print("[PermissionRestore] Gotowe")

        return overwrites
