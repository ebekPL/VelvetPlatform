class CommandRegistry:

    COMMANDS = [

        # =========================
        # Moderation
        # =========================

        {
            "module": "moderation",
            "name": "/ban",
            "description": "Banuje użytkownika.",
            "usage": "/ban user:<user> reason:<powód>"
        },

        {
            "module": "moderation",
            "name": "/kick",
            "description": "Wyrzuca użytkownika.",
            "usage": "/kick user:<user> reason:<powód>"
        },

        {
            "module": "moderation",
            "name": "/timeout",
            "description": "Nadaje timeout.",
            "usage": "/timeout user:<user> minutes:<czas>"
        },

        {
            "module": "moderation",
            "name": "/untimeout",
            "description": "Usuwa timeout.",
            "usage": "/untimeout user:<user>"
        },

        {
            "module": "moderation",
            "name": "/warn",
            "description": "Nadaje ostrzeżenie.",
            "usage": "/warn user:<user> reason:<powód>"
        },

        {
            "module": "moderation",
            "name": "/warnings",
            "description": "Lista ostrzeżeń.",
            "usage": "/warnings user:<user>"
        },

        {
            "module": "moderation",
            "name": "/delwarn",
            "description": "Usuwa ostrzeżenie.",
            "usage": "/delwarn id:<warn>"
        },

        {
            "module": "moderation",
            "name": "/clearwarnings",
            "description": "Czyści ostrzeżenia.",
            "usage": "/clearwarnings user:<user>"
        },

        {
            "module": "moderation",
            "name": "/history",
            "description": "Historia użytkownika.",
            "usage": "/history user:<user>"
        },

        {
            "module": "moderation",
            "name": "/case",
            "description": "Pokazuje sprawę.",
            "usage": "/case id:<case>"
        },

        {
            "module": "moderation",
            "name": "/cases",
            "description": "Lista spraw.",
            "usage": "/cases"
        },

        {
            "module": "moderation",
            "name": "/case_edit",
            "description": "Edytuje sprawę.",
            "usage": "/case_edit"
        },

        {
            "module": "moderation",
            "name": "/case_close",
            "description": "Zamyka sprawę.",
            "usage": "/case_close"
        },

        {
            "module": "moderation",
            "name": "/modstats",
            "description": "Statystyki moderatora.",
            "usage": "/modstats"
        },

        {
            "module": "moderation",
            "name": "/modleaderboard",
            "description": "Ranking moderatorów.",
            "usage": "/modleaderboard"
        }

    ]

    @classmethod
    def all(cls):
        return cls.COMMANDS

    @classmethod
    def module(cls, module: str):

        return [
            command
            for command in cls.COMMANDS
            if command["module"] == module
        ]

    @classmethod
    def register(
        cls,
        command: dict
    ):

        cls.COMMANDS.append(command)
