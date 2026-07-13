import discord


class AutoModScreens:

    @staticmethod
    def dashboard():

        embed = discord.Embed(
            title="⚙️ Velvet AutoMod",
            description="Panel zarządzania AutoModem.",
            color=discord.Color.blurple()
        )

        embed.add_field(
            name="📦 Moduły",
            value="Konfiguracja detectorów",
            inline=False
        )

        embed.add_field(
            name="⚡ Akcje",
            value="Akcje wykonywane przez AutoMod",
            inline=False
        )

        embed.add_field(
            name="🚫 Wyjątki",
            value="Role • Kanały • Użytkownicy",
            inline=False
        )

        embed.add_field(
            name="📈 Statystyki",
            value="Historia wykryć",
            inline=False
        )

        embed.add_field(
            name="⚙️ Ustawienia",
            value="Globalne ustawienia",
            inline=False
        )

        return embed


    @staticmethod
    def overrides():

        return discord.Embed(

            title="🚫 Wyjątki AutoModa",

            description=(
                "Wybierz typ wyjątku."
            ),

            color=discord.Color.red()

        )


    @staticmethod
    def modules():

        return discord.Embed(

            title="📦 Moduły",

            description="Konfiguracja modułów.",

            color=discord.Color.blurple()

        )


    @staticmethod
    def statistics():

        return discord.Embed(

            title="📈 Statystyki",

            description="Statystyki AutoModa.",

            color=discord.Color.green()

        )


    @staticmethod
    def actions():

        return discord.Embed(

            title="⚡ Akcje",

            description="Konfiguracja akcji.",

            color=discord.Color.orange()

        )


    @staticmethod
    def settings():

        return discord.Embed(

            title="⚙️ Ustawienia",

            description="Globalne ustawienia.",

            color=discord.Color.dark_grey()

        )
