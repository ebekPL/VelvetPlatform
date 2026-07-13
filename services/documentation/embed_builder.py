import discord


class DocumentationEmbedBuilder:

    @staticmethod
    def module(data: dict):

        embed = discord.Embed(
            title=data["title"],
            description=data["description"],
            color=discord.Color.blurple()
        )

        embed.add_field(
            name="✨ Funkcje",
            value="\n".join(
                f"• {feature}"
                for feature in data["features"]
            ) or "Brak",
            inline=False
        )

        if data["commands"]:

            commands = "\n".join(
                command["name"]
                for command in data["commands"]
            )

        else:

            commands = "Brak komend."

        embed.add_field(
            name="📋 Komendy",
            value=commands,
            inline=False
        )

        embed.set_footer(
            text=(
                f"Liczba komend: "
                f"{len(data['commands'])}"
            )
        )

        return embed

    @staticmethod
    def command(command: dict):

        embed = discord.Embed(
            title=command["name"],
            description=command["description"],
            color=discord.Color.green()
        )

        embed.add_field(
            name="📖 Użycie",
            value=command["usage"],
            inline=False
        )

        if command.get("example"):

            embed.add_field(
                name="💡 Przykład",
                value=command["example"],
                inline=False
            )

        if command.get("permissions"):

            embed.add_field(
                name="🔒 Uprawnienia",
                value="\n".join(
                    command["permissions"]
                ),
                inline=False
            )

        if command.get("related"):

            embed.add_field(
                name="🔗 Powiązane",
                value="\n".join(
                    command["related"]
                ),
                inline=False
            )

        if command.get("status"):

            status = command["status"]

            icons = {
                "stable": "🟢 Stable",
                "beta": "🟡 Beta",
                "planned": "🔴 Planned"
            }

            embed.add_field(
                name="📦 Status",
                value=icons.get(
                    status,
                    status
                ),
                inline=False
            )

        return embed
