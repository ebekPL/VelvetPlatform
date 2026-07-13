class ModuleDocs:

    MODULES = {

        "moderation": {
            "title": "👮 Moderation",
            "description": "Komendy odpowiedzialne za moderację użytkowników.",
            "features": [
                "Ban",
                "Kick",
                "Timeout",
                "Warn",
                "History",
                "Cases",
                "Moderator Statistics"
            ]
        },

        "automod": {
            "title": "🤖 AutoMod",
            "description": "Automatyczna moderacja wiadomości oraz ochrona czatu.",
            "features": [
                "Flood",
                "Spam",
                "Duplicate",
                "Links",
                "Invites",
                "Caps",
                "Mentions",
                "Emoji",
                "Attachments",
                "Profanity",
                "Scam Detection"
            ]
        },

        "antinuke": {
            "title": "🛡️ AntiNuke",
            "description": "System zabezpieczający serwer przed masowymi atakami.",
            "features": [
                "Whitelist",
                "Punishments",
                "Channel Protection",
                "Role Protection",
                "Webhook Protection",
                "Bot Protection",
                "Ban Protection",
                "Kick Protection"
            ]
        },

        "logs": {
            "title": "📋 Logs",
            "description": "System logowania wszystkich zdarzeń na serwerze.",
            "features": [
                "Message Logs",
                "Member Logs",
                "Role Logs",
                "Channel Logs",
                "Voice Logs",
                "Webhook Logs",
                "Emoji Logs"
            ]
        },

        "backup": {
            "title": "💾 Backup",
            "description": "Tworzenie oraz przywracanie kopii zapasowych serwera.",
            "features": [
                "Backup",
                "Restore",
                "Latest Restore",
                "Compare",
                "Verify",
                "Import"
            ]
        },

        "statistics": {
            "title": "📊 Statistics",
            "description": "Statystyki działania wszystkich modułów.",
            "features": [
                "Moderation Stats",
                "AutoMod Stats",
                "AntiNuke Stats",
                "Logs Stats",
                "Backup Stats"
            ]
        },

        "diagnostics": {
            "title": "🛠 Diagnostics",
            "description": "Diagnostyka i sprawdzanie poprawności działania bota.",
            "features": [
                "Health Check",
                "Permissions",
                "Database",
                "Performance",
                "Cache"
            ]
        },

        "information": {
            "title": "ℹ️ Information",
            "description": "Informacje o VelvetManager.",
            "features": [
                "Bot Info",
                "Version",
                "Ping",
                "Guild Count",
                "Command Count",
                "Changelog"
            ]
        },

        "settings": {
            "title": "⚙️ Settings",
            "description": "Globalna konfiguracja VelvetManager.",
            "features": [
                "General Settings",
                "Modules",
                "Permissions",
                "Configuration"
            ]
        }

    }

    @classmethod
    def get(cls, module_id: str):

        return cls.MODULES.get(module_id)

    @classmethod
    def all(cls):

        return cls.MODULES
