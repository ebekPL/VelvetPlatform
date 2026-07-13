class ModuleRegistry:

    MODULES = [

        {
            "id": "moderation",
            "name": "Moderation",
            "emoji": "👮",
            "description": "System moderacji serwera."
        },

        {
            "id": "automod",
            "name": "AutoMod",
            "emoji": "🤖",
            "description": "Automatyczna moderacja."
        },

        {
            "id": "antinuke",
            "name": "AntiNuke",
            "emoji": "🛡️",
            "description": "Ochrona serwera."
        },

        {
            "id": "logs",
            "name": "Logs",
            "emoji": "📋",
            "description": "System logów."
        },

        {
            "id": "backup",
            "name": "Backup",
            "emoji": "💾",
            "description": "Backup i restore."
        },

        {
            "id": "documentation",
            "name": "Documentation",
            "emoji": "📚",
            "description": "Dokumentacja komend."
        },

        {
            "id": "statistics",
            "name": "Statistics",
            "emoji": "📊",
            "description": "Statystyki modułów."
        },

        {
            "id": "diagnostics",
            "name": "Diagnostics",
            "emoji": "🛠️",
            "description": "Diagnostyka bota."
        },

        {
            "id": "information",
            "name": "Information",
            "emoji": "ℹ️",
            "description": "Informacje o bocie."
        },

        {
            "id": "settings",
            "name": "Settings",
            "emoji": "⚙️",
            "description": "Ustawienia globalne."
        }

    ]

    @classmethod
    def all(cls):

        return cls.MODULES

    @classmethod
    def get(cls, module_id: str):

        for module in cls.MODULES:

            if module["id"] == module_id:

                return module

        return None

    @classmethod
    def register(
        cls,
        module: dict
    ):

        cls.MODULES.append(module)
