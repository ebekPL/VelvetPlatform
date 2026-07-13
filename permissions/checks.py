from functools import wraps


def require_level(level):

    def decorator(func):

        @wraps(func)
        async def wrapper(
            interaction,
            *args,
            **kwargs
        ):

            if interaction.user.guild_permissions.administrator:
                return await func(
                    interaction,
                    *args,
                    **kwargs
                )

            await interaction.response.send_message(
                "❌ Brak uprawnień.",
                ephemeral=True
            )

        return wrapper

    return decorator
