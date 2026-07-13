import base64
import discord


class GuildSerializer:

    @staticmethod
    async def serialize(guild: discord.Guild):

        icon = None
        banner = None
        splash = None
        discovery_splash = None

        try:
            if guild.icon:
                icon = base64.b64encode(
                    await guild.icon.read()
                ).decode("utf-8")
        except Exception:
            pass

        try:
            if guild.banner:
                banner = base64.b64encode(
                    await guild.banner.read()
                ).decode("utf-8")
        except Exception:
            pass

        try:
            if guild.splash:
                splash = base64.b64encode(
                    await guild.splash.read()
                ).decode("utf-8")
        except Exception:
            pass

        try:
            if guild.discovery_splash:
                discovery_splash = base64.b64encode(
                    await guild.discovery_splash.read()
                ).decode("utf-8")
        except Exception:
            pass

        return {

            "id": guild.id,

            "name": guild.name,

            "description": guild.description,

            "icon": icon,

            "banner": banner,

            "splash": splash,

            "discovery_splash": discovery_splash,

            "verification_level":
                guild.verification_level.value,

            "default_notifications":
                guild.default_notifications.value,

            "explicit_content_filter":
                guild.explicit_content_filter.value,

            "preferred_locale":
                str(guild.preferred_locale),

            "afk_timeout":
                guild.afk_timeout,

            "premium_tier":
                guild.premium_tier,

            "premium_subscription_count":
                guild.premium_subscription_count

        }
