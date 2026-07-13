import discord


class CategoryRestore:

    @staticmethod
    async def restore(
        guild: discord.Guild,
        categories: list,
        role_map: dict
    ):

        category_map = {}

        existing = {
            category.name: category
            for category in guild.categories
        }

        for category_data in categories:

            category = existing.get(
                category_data["name"]
            )

            if category is None:

                try:

                    category = await guild.create_category(
                        name=category_data["name"]
                    )

                except Exception as e:
                    print(e)
                    continue

            category_map[
                category_data["id"]
            ] = category

        return category_map
