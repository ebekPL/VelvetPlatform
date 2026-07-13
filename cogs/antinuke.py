import discord

from discord.ext import commands
from discord import app_commands

from services.antinuke_config_service import AntiNukeConfigService
from services.embed_service import EmbedService
from services.colors import SUCCESS, ERROR, INFO


class AntiNuke(commands.Cog):

    antinuke = app_commands.Group(
        name="antinuke",
        description="Konfiguracja systemu AntiNuke."
    )

    whitelist = app_commands.Group(
        name="whitelist",
        description="Zarządzanie whitelistą.",
        parent=antinuke
    )

    def __init__(self, bot):
        self.bot = bot

    # -------------------------------------------------
    # ENABLE
    # -------------------------------------------------

    @antinuke.command(
        name="enable",
        description="Włącza AntiNuke."
    )
    async def enable(
        self,
        interaction: discord.Interaction
    ):

        AntiNukeConfigService.set_enabled(
            interaction.guild.id,
            True
        )

        embed = EmbedService.create(
            "🛡 AntiNuke",
            SUCCESS
        )

        embed.description = "✅ AntiNuke został włączony."

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )

    # -------------------------------------------------
    # DISABLE
    # -------------------------------------------------

    @antinuke.command(
        name="disable",
        description="Wyłącza AntiNuke."
    )
    async def disable(
        self,
        interaction: discord.Interaction
    ):

        AntiNukeConfigService.set_enabled(
            interaction.guild.id,
            False
        )

        embed = EmbedService.create(
            "🛡 AntiNuke",
            ERROR
        )

        embed.description = "❌ AntiNuke został wyłączony."

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )

    # -------------------------------------------------
    # STATUS
    # -------------------------------------------------

    @antinuke.command(
        name="status",
        description="Pokazuje konfigurację."
    )
    async def status(
        self,
        interaction: discord.Interaction
    ):

        data = AntiNukeConfigService.load(
            interaction.guild.id
        )

        embed = EmbedService.create(
            "🛡 Konfiguracja AntiNuke",
            INFO
        )

        embed.add_field(
            name="Status",
            value="🟢 Włączony" if data["enabled"] else "🔴 Wyłączony",
            inline=False
        )

        embed.add_field(
            name="Kara",
            value=data["punishment"].capitalize(),
            inline=False
        )

        embed.add_field(
            name="Channel Delete",
            value=str(data["channel_delete_limit"]),
            inline=True
        )

        embed.add_field(
            name="Channel Create",
            value=str(data["channel_create_limit"]),
            inline=True
        )

        embed.add_field(
            name="Role Delete",
            value=str(data["role_delete_limit"]),
            inline=True
        )

        embed.add_field(
            name="Role Create",
            value=str(data["role_create_limit"]),
            inline=True
        )

        embed.add_field(
            name="Ban",
            value=str(data["ban_limit"]),
            inline=True
        )

        embed.add_field(
            name="Webhook",
            value=str(data["webhook_limit"]),
            inline=True
        )

        embed.add_field(
            name="Whitelist",
            value=str(len(data["whitelist"])),
            inline=False
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )

    # -------------------------------------------------
    # PUNISHMENT
    # -------------------------------------------------

    @app_commands.choices(
        punishment=[
            app_commands.Choice(name="Ban", value="ban"),
            app_commands.Choice(name="Kick", value="kick"),
            app_commands.Choice(name="Timeout", value="timeout")
        ]
    )
    @antinuke.command(
        name="punishment",
        description="Ustawia karę."
    )
    async def punishment(
        self,
        interaction: discord.Interaction,
        punishment: app_commands.Choice[str]
    ):

        AntiNukeConfigService.set_punishment(
            interaction.guild.id,
            punishment.value
        )

        embed = EmbedService.create(
            "🛡 AntiNuke",
            SUCCESS
        )

        embed.description = (
            f"✅ Ustawiono karę: **{punishment.name}**."
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )

    # -------------------------------------------------
    # LIMIT
    # -------------------------------------------------

    @app_commands.choices(
        action=[
            app_commands.Choice(name="Channel Delete", value="channel_delete_limit"),
            app_commands.Choice(name="Channel Create", value="channel_create_limit"),
            app_commands.Choice(name="Role Delete", value="role_delete_limit"),
            app_commands.Choice(name="Role Create", value="role_create_limit"),
            app_commands.Choice(name="Ban", value="ban_limit"),
            app_commands.Choice(name="Webhook", value="webhook_limit")
        ]
    )
    @antinuke.command(
        name="limit",
        description="Ustawia limit."
    )
    async def limit(
        self,
        interaction: discord.Interaction,
        action: app_commands.Choice[str],
        value: app_commands.Range[int, 1, 100]
    ):

        AntiNukeConfigService.set_limit(
            interaction.guild.id,
            action.value,
            value
        )

        embed = EmbedService.create(
            "🛡 AntiNuke",
            SUCCESS
        )

        embed.description = (
            f"✅ {action.name}: **{value}**"
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )

    # -------------------------------------------------
    # WHITELIST ADD
    # -------------------------------------------------

    @whitelist.command(
        name="add",
        description="Dodaje użytkownika."
    )
    async def whitelist_add(
        self,
        interaction: discord.Interaction,
        member: discord.Member
    ):

        AntiNukeConfigService.add_whitelist(
            interaction.guild.id,
            member.id
        )

        await interaction.response.send_message(
            f"✅ {member.mention} dodany do whitelisty.",
            ephemeral=True
        )

    # -------------------------------------------------
    # WHITELIST REMOVE
    # -------------------------------------------------

    @whitelist.command(
        name="remove",
        description="Usuwa użytkownika."
    )
    async def whitelist_remove(
        self,
        interaction: discord.Interaction,
        member: discord.Member
    ):

        AntiNukeConfigService.remove_whitelist(
            interaction.guild.id,
            member.id
        )

        await interaction.response.send_message(
            f"🗑 {member.mention} usunięty z whitelisty.",
            ephemeral=True
        )

    # -------------------------------------------------
    # WHITELIST LIST
    # -------------------------------------------------

    @whitelist.command(
        name="list",
        description="Wyświetla whitelistę."
    )
    async def whitelist_list(
        self,
        interaction: discord.Interaction
    ):

        users = AntiNukeConfigService.get_whitelist(
            interaction.guild.id
        )

        embed = EmbedService.create(
            "👥 Whitelist",
            INFO
        )

        if not users:

            embed.description = "Brak użytkowników."

        else:

            embed.description = "\n".join(
                f"<@{user_id}> (`{user_id}`)"
                for user_id in users
            )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )


async def setup(bot):

    await bot.add_cog(
        AntiNuke(bot)
    )
