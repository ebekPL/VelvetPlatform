import discord


class PermissionService:

    @staticmethod
    def can_moderate(
        guild: discord.Guild,
        moderator: discord.Member,
        target: discord.Member
    ) -> tuple[bool, str | None]:

        if target.id == moderator.id:
            return (
                False,
                "❌ Nie możesz wykonać tej akcji na sobie."
            )

        if target.id == guild.owner_id:
            return (
                False,
                "❌ Nie możesz wykonać tej akcji na właścicielu serwera."
            )

        if moderator.id != guild.owner_id:

            if target.top_role >= moderator.top_role:
                return (
                    False,
                    "❌ Ten użytkownik ma równą lub wyższą rolę od Ciebie."
                )

        me = guild.me

        if me is None:
            return (
                False,
                "❌ Nie udało się pobrać danych bota."
            )

        if target.top_role >= me.top_role:
            return (
                False,
                "❌ Moja rola jest zbyt nisko, aby wykonać tę akcję."
            )

        return (
            True,
            None
        )
