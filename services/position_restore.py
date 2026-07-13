import asyncio
import discord


class PositionRestore:

    @staticmethod
    async def restore_roles(
        guild: discord.Guild,
        roles: list,
        context
    ):

        positions = {}

        for role_data in roles:

            role = context.role_map.get(
                role_data["id"]
            )

            if role is None:
                continue

            if role.is_default():
                continue

            positions[role] = role_data["position"]

        try:
            await guild.edit_role_positions(
                positions=positions
            )

        except Exception as e:

            print(
                f"[RolePosition] {e}"
            )

    @staticmethod
    async def restore_categories(
        categories: list,
        context
    ):

        categories = sorted(
            categories,
            key=lambda c: c["position"]
        )

        for category_data in categories:

            category = context.category_map.get(
                category_data["id"]
            )

            if category is None:
                continue

            try:

                await category.edit(
                    position=category_data["position"]
                )

                await asyncio.sleep(0.5)

            except Exception as e:

                print(
                    f"[CategoryPosition] {category.name}: {e}"
                )

    @staticmethod
    async def restore_channels(
        channels: list,
        context
    ):

        channels = sorted(
            channels,
            key=lambda c: c["position"]
        )

        for channel_data in channels:

            channel = context.channel_map.get(
                channel_data["id"]
            )

            if channel is None:
                continue

            try:

                await channel.edit(
                    position=channel_data["position"]
                )

                await asyncio.sleep(0.5)

            except Exception as e:

                print(
                    f"[ChannelPosition] {channel.name}: {e}"
                )
