from services.plugins.base_plugin import BasePlugin
from services.logger_service import Logger
from services.settings.settings_types import (
    ToggleSetting,
    NumberSetting
)


class Plugin(BasePlugin):

    id = "backup"
    name = "Backup"
    version = "1.0.0"

    description = (
        "Tworzenie, zarządzanie oraz przywracanie kopii zapasowych serwera."
    )

    module = {
        "id": "backup",
        "name": "Backup",
        "emoji": "💾",
        "description": "System kopii zapasowych serwera."
    }

    docs = {
        "title": "💾 Backup",
        "description": "Tworzenie i przywracanie kopii zapasowych serwera.",
        "features": [
            "Tworzenie backupu",
            "Przywracanie backupu",
            "Przywracanie najnowszego backupu",
            "Porównywanie backupów",
            "Weryfikacja backupów",
            "Import backupów"
        ]
    }

    commands = [
        {
            "module": "backup",
            "name": "/backup",
            "description": "Tworzy kopię zapasową serwera.",
            "usage": "/backup",
            "status": "stable"
        },
        {
            "module": "backup",
            "name": "/backups",
            "description": "Wyświetla listę kopii zapasowych.",
            "usage": "/backups",
            "status": "stable"
        },
        {
            "module": "backup",
            "name": "/restore",
            "description": "Przywraca wybraną kopię zapasową.",
            "usage": "/restore",
            "status": "stable"
        }
    ]

    settings = [
        ToggleSetting(
            id="enabled",
            name="Włącz moduł Backup",
            description="Włącza lub wyłącza system tworzenia kopii zapasowych.",
            default=True
        ),
        NumberSetting(
            id="max_backups",
            name="Maksymalna liczba backupów",
            description="Maksymalna liczba przechowywanych kopii zapasowych.",
            default=20,
            minimum=1,
            maximum=100
        )
    ]

    statistics = {
        "backups_created": 0,
        "restores": 0
    }

    capabilities = {
        "dashboard": True,
        "panel": True,
        "documentation": True,
        "statistics": True,
        "search": True,
        "settings": True
    }

    async def load(self):
        Logger.success(
            "Plugin Backup został załadowany."
        )

    async def open_dashboard(
        self,
        interaction
    ):

        from ui.backup.controller import BackupController

        await BackupController.show(
            interaction
        )
