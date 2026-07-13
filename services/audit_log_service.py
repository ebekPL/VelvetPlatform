import discord


class AuditLogService:

    @staticmethod
    async def get_entry(
        guild: discord.Guild,
        action: discord.AuditLogAction,
        target_id: int
    ):

        try:

            async for entry in guild.audit_logs(
                limit=5,
                action=action
            ):

                if entry.target.id == target_id:
                    return entry

        except discord.Forbidden:
            return None

        return None
