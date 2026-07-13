from services.plugins.base_plugin import BasePlugin

from services.settings.settings_types import (
    ToggleSetting,
    NumberSetting,
    SelectSetting
)


class Plugin(BasePlugin):

    id = "automod"

    name = "AutoMod"

    version = "2.0.0"

    description = "Zaawansowany system automatycznej moderacji."

    module = {
        "id": "automod",
        "name": "AutoMod",
        "emoji": "🛡",
        "description": "Automatyczna moderacja wiadomości."
    }

    docs = {
        "title": "🛡 AutoMod",
        "description": "System automatycznej moderacji Velvet Manager.",
        "features": [
            "Spam",
            "Flood",
            "Duplicate",
            "Links",
            "Invites",
            "Caps",
            "Mentions",
            "Emoji Spam",
            "Attachment Spam"
        ]
    }

    commands = [
        {
            "module": "automod",
            "name": "/automod",
            "description": "Otwiera panel AutoModa.",
            "usage": "/automod",
            "status": "stable"
        }
    ]

    settings = [

        ToggleSetting(
            id="enabled",
            name="Enable AutoMod",
            description="Włącza lub wyłącza AutoModa.",
            default=True
        ),

        ToggleSetting(
            id="spam_enabled",
            name="Spam",
            description="Włącza detector spamu.",
            default=True
        ),

        NumberSetting(
            id="spam_limit",
            name="Spam Limit",
            description="Liczba identycznych wiadomości.",
            default=5,
            minimum=2,
            maximum=20
        ),

        SelectSetting(
            id="spam_action",
            name="Spam Action",
            description="Akcja wykonywana po wykryciu.",
            default="delete",
            options=[
                ("Delete", "delete"),
                ("Warn", "warn"),
                ("Timeout", "timeout"),
                ("Kick", "kick"),
                ("Ban", "ban")
            ]
        ),

        ToggleSetting(
            id="flood_enabled",
            name="Flood",
            description="Włącza detector flood.",
            default=True
        ),

        NumberSetting(
            id="flood_limit",
            name="Flood Limit",
            description="Maksymalna liczba wiadomości.",
            default=5,
            minimum=2,
            maximum=20
        ),

        ToggleSetting(
            id="links_enabled",
            name="Links",
            description="Blokowanie linków.",
            default=False
        ),

        ToggleSetting(
            id="invites_enabled",
            name="Invites",
            description="Blokowanie zaproszeń Discord.",
            default=True
        ),

        ToggleSetting(
            id="caps_enabled",
            name="Caps",
            description="Wykrywanie CAPS.",
            default=False
        ),

        ToggleSetting(
            id="mentions_enabled",
            name="Mentions",
            description="Mass Mention.",
            default=True
        ),

        ToggleSetting(
            id="emojis_enabled",
            name="Emoji Spam",
            description="Spam emoji.",
            default=True
        ),

        NumberSetting(
            id="emojis_limit",
            name="Emoji Limit",
            description="Limit emoji.",
            default=8,
            minimum=2,
            maximum=50
        ),

        ToggleSetting(
            id="attachments_enabled",
            name="Attachments",
            description="Spam załącznikami.",
            default=True
        ),

        NumberSetting(
            id="attachments_limit",
            name="Attachment Limit",
            description="Limit załączników.",
            default=3,
            minimum=1,
            maximum=10
        )

    ]

    statistics = {
        "spam": 0,
        "flood": 0,
        "duplicate": 0,
        "links": 0,
        "invites": 0,
        "caps": 0,
        "mentions": 0,
        "emojis": 0,
        "attachments": 0
    }

    capabilities = {
        "dashboard": True,
        "documentation": True,
        "statistics": True,
        "search": True,
        "settings": True
    }

    async def load(self):

        print(
            "[AutoModPlugin] Loaded."
        )

    async def open_dashboard(
        self,
        interaction
    ):
        from ui.automod.main_view import AutoModMainView

        await AutoModMainView.show(
            interaction
        )
