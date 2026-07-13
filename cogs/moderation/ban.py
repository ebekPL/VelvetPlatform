import discord

from discord.ext import commands
from discord import app_commands

from services.embed_service import EmbedService
from services.log_service import LogService
from services.logger_service import Logger
from services.moderation_service import ModerationService
from services.colors import ERROR


class Ban(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="ban",
        description="Banuje użytkownika."
    )
    @app_commands.default_permissions(
        ban_members=True
    )
    @app_commands.describe(
        member="Użytkownik do zbanowania",
        reason="Powód bana"
    )
    async def ban(
        self,
        interaction: discord.Interaction,
        member: discord.Member,
        reason: str = "Brak powodu"
    ):

        await interaction.response.defer(
            ephemeral=True
        )

        # Nie pozwól zbanować samego siebie
        if member.id == interaction.user.id:

            return await interaction.followup.send(
                "❌ Nie możesz zbanować samego siebie."
            )

        # Nie pozwól zbanować właściciela
        if member.id == interaction.guild.owner_id:

            return await interaction.followup.send(
                "❌ Nie możesz zbanować właściciela serwera."
            )

        # Hierarchia ról
        if member.top_role >= interaction.user.top_role:

            return await interaction.followup.send(
                "❌ Ten użytkownik ma równą lub wyższą rolę."
            )

        # Hierarchia bota
        if member.top_role >= interaction.guild.me.top_role:

            return await interaction.followup.send(
                "❌ Moja rola jest zbyt nisko."
            )

        # DM przed banem (opcjonalne)
        try:

            dm = EmbedService.create(
                "🔨 Zostałeś zbanowany",
                ERROR
            )

            dm.description = (
                f"Serwer: **{interaction.guild.name}**\n"
                f"Powód: **{reason}**"
            )

            await member.send(
                embed=dm
            )

        except Exception:
            pass

        await ModerationService.ban(
            guild=interaction.guild,
            member=member,
            moderator=interaction.user,
            reason=reason
        )

        embed = EmbedService.create(
            "🔨 Ban",
            ERROR
        )

        embed.add_field(
            name="👤 Użytkownik",
            value=member.mention,
            inline=False
        )

        embed.add_field(
            name="🛡 Moderator",
            value=interaction.user.mention,
            inline=False
        )

        embed.add_field(
            name="📝 Powód",
            value=reason,
            inline=False
        )

        await LogService.send(
            interaction.guild,
            embed
        )

        Logger.success(
            f"{interaction.user} zbanował {member}"
        )

        await interaction.followup.send(
            embed=embed
        )


async def setup(bot):

    await bot.add_cog(
        Ban(bot)
    )
