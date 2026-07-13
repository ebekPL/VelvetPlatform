class BasePlugin:

    id = ""
    name = ""
    version = "1.0.0"
    author = "Velvet"
    description = ""

    # Rejestracja modułu
    module = None

    # Komendy pluginu
    commands = []

    # Dokumentacja pluginu
    docs = None

    # Statystyki pluginu
    statistics = {}

    # Dynamiczne ustawienia pluginu
    settings = []

    # Domyślna konfiguracja
    config = {
        "enabled": True
    }

    # Możliwości pluginu
    capabilities = {
        "dashboard": False,
        "panel": False,
        "documentation": False,
        "statistics": False,
        "search": False,
        "settings": False
    }

    async def load(self):
        pass

    async def get_statistics(self):
        return self.statistics

    async def open_dashboard(
        self,
        interaction
    ):
        raise NotImplementedError(
            f"{self.id} does not implement open_dashboard()."
        )

    async def open_statistics(
        self,
        interaction
    ):
        raise NotImplementedError(
            f"{self.id} does not implement open_statistics()."
        )

    async def open_documentation(
        self,
        interaction
    ):
        raise NotImplementedError(
            f"{self.id} does not implement open_documentation()."
        )
