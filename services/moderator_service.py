class ModeratorService:

    @staticmethod
    def get_id(
        moderator
    ) -> int:

        return moderator.id

    @staticmethod
    def get_name(
        moderator
    ) -> str:

        if hasattr(
            moderator,
            "display_name"
        ):
            return moderator.display_name

        if hasattr(
            moderator,
            "name"
        ):
            return moderator.name

        return str(
            moderator
        )

    @staticmethod
    def is_system(
        moderator
    ) -> bool:

        return getattr(
            moderator,
            "system",
            False
        )
