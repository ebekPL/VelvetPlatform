from enum import Enum


class AutoModAction(str, Enum):

    NONE = "none"

    DELETE = "delete"

    WARN = "warn"

    TIMEOUT = "timeout"

    KICK = "kick"

    BAN = "ban"


class AutoModDetector(str, Enum):

    SPAM = "spam"

    FLOOD = "flood"

    DUPLICATE = "duplicate"

    LINKS = "links"

    INVITES = "invites"

    CAPS = "caps"

    EMOJIS = "emojis"

    MENTIONS = "mentions"

    ATTACHMENTS = "attachments"

    PROFANITY = "profanity"

    SCAM = "scam"
