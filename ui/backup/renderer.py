import discord

from services.backup_info_service import BackupInfoService


class BackupRenderer:

    @staticmethod
    def list(backups: list[str]):

        embed = discord.Embed(
            title="💾 Backupy",
            description="Wybierz backup z listy.",
            color=discord.Color.blurple()
        )

        if backups:

            embed.add_field(
                name="Dostępne backupy",
                value="\n".join(
                    f"`{i+1:02}` • {name}"
                    for i, name in enumerate(backups)
                ),
                inline=False
            )

        else:

            embed.description = "Brak backupów."

        return embed

    @staticmethod
    def details(path):

        info = BackupInfoService.get_info(path)

        embed = discord.Embed(
            title="📦 Informacje o backupie",
            color=discord.Color.blurple()
        )

        embed.add_field(
            name="📄 Nazwa",
            value=path.name,
            inline=False
        )

        embed.add_field(
            name="🏠 Serwer",
            value=info["guild"],
            inline=True
        )

        embed.add_field(
            name="👤 Autor",
            value=info["author"],
            inline=True
        )

        embed.add_field(
            name="📅 Data",
            value=info["created_at"],
            inline=False
        )

        embed.add_field(
            name="🎭 Role",
            value=info["roles"],
            inline=True
        )

        embed.add_field(
            name="📁 Kategorie",
            value=info["categories"],
            inline=True
        )

        embed.add_field(
            name="💬 Kanały",
            value=info["channels"],
            inline=True
        )

        embed.add_field(
            name="😀 Emoji",
            value=info["emojis"],
            inline=True
        )

        embed.add_field(
            name="🎟 Stickery",
            value=info["stickers"],
            inline=True
        )

        embed.set_footer(
            text=f"Wersja backupu: {info['version']}"
        )

        return embed
