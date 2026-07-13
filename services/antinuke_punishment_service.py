import discord

from datetime import timedelta


class AntiNukePunishmentService:

    @staticmethod
    async def execute(
        guild: discord.Guild,
        member: discord.Member,
        punishment: str
    ):

        try:

            if punishment == "ban":

                await guild.ban(
                    member,
                    reason="Velvet AntiNuke"
                )

            elif punishment == "kick":

                await member.kick(
                    reason="Velvet AntiNuke"
                )

            elif punishment == "timeout":

                await member.timeout(
                    discord.utils.utcnow() + timedelta(days=1),
                    reason="Velvet AntiNuke"
                )

        except discord.Forbidden:

            print(
                f"[ANTINUKE] Brak uprawnień do ukarania {member}."
            )

        except Exception as e:

            print(
                f"[ANTINUKE] {type(e).__name__}: {e}"
            )
