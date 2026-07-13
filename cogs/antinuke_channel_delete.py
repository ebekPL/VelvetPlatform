import discord

from discord.ext import commands

from services.antinuke_config_service import AntiNukeConfigService
from services.antinuke_counter_service import AntiNukeCounterService


class AntiNukeChannelDelete(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_guild_channel_delete(
        self,
        channel: discord.abc.GuildChannel
    ):

        guild = channel.guild

        if not AntiNukeConfigService.enabled(
            guild.id
        ):
            return

        try:

            async for entry in guild.audit_logs(
                limit=1,
                action=discord.AuditLogAction.channel_delete
            ):

                user = entry.user

                count = AntiNukeCounterService.increment(
                    guild.id,
                    user.id,
                    "channel_delete"
                )

                config = AntiNukeConfigService.load(
                    guild.id
                )

                print("-" * 50)
                print("[ANTINUKE]")
                print(f"Serwer : {guild.name}")
                print(f"Sprawca: {user} ({user.id})")
                print(f"Kanał  : {channel.name}")
                print(
                    f"Licznik: {count}/{config['channel_delete_limit']}"
                )

                if count >= config["channel_delete_limit"]:

                    print(
                        "[ANTINUKE] LIMIT PRZEKROCZONY!"
                    )

                print("-" * 50)

                break

        except Exception as e:

            print(
                f"[ANTINUKE] Błąd: {e}"
            )


async def setup(bot):

    await bot.add_cog(
        AntiNukeChannelDelete(bot)
    )
