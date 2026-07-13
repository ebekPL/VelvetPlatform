import json
import discord

from context.restore_context import RestoreContext

from services.guild_restore import GuildRestore
from services.role_restore import RoleRestore
from services.category_restore import CategoryRestore
from services.channel_restore import ChannelRestore
from services.position_restore import PositionRestore
from services.emoji_restore import EmojiRestore
from services.sticker_restore import StickerRestore

class RestoreService:

    @staticmethod
    async def load(path: str):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    async def restore(
        guild: discord.Guild,
        path: str
    ):

        data = await RestoreService.load(path)
        print("[RESTORE] Start")

        context = RestoreContext()

        # Serwer
        print("[RESTORE] Guild")
        await GuildRestore.restore(
            guild,
            data["guild"]
        )

        # Role
        print("[RESTORE] Roles")
        context.role_map = await RoleRestore.restore(
            guild,
            data["roles"]
        )

        print("[RESTORE] Role positions")
        await PositionRestore.restore_roles(
            guild,
            data["roles"],
            context
        )


        # Kategorie
        print("[RESTORE] Categories")
        context.category_map = await CategoryRestore.restore(
            guild,
            data["categories"],
            context.role_map
        )

        print("[RESTORE] Channels")
        await ChannelRestore.restore(
            guild,
            data["channels"],
            context
        )

        # Kolejność kategorii
        print("[RESTORE] Category positions")
        await PositionRestore.restore_categories(
            data["categories"],
            context
        )

        # Kolejność kanałów
        print("[RESTORE] Channel positions")
        await PositionRestore.restore_channels(
            data["channels"],
            context
        )

        # Emoji
        print("[RESTORE] Emojis")
        await EmojiRestore.restore(
            guild,
            data.get("emojis", [])
        )

        print("[RESTORE] Stickers")
        await StickerRestore.restore(
            guild,
            data.get("stickers", [])
        )

        print("[RESTORE] Done")

        return context
