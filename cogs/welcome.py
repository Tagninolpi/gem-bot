"""Welcome feature: ping new members in the welcome channel with a 'Discover the server' button."""

import logging

import discord
from discord.ext import commands

import config
from views.welcome_view import WelcomeView

log = logging.getLogger(__name__)

GOLD = 0xD9A441


class Welcome(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    async def cog_load(self) -> None:
        # Re-register the button so it keeps working after a restart.
        self.bot.add_view(WelcomeView())

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member) -> None:
        if member.bot:
            return

        channel = member.guild.get_channel(config.WELCOME_CHANNEL_ID)
        if not isinstance(channel, discord.abc.Messageable):
            log.warning("Welcome channel %s not found", config.WELCOME_CHANNEL_ID)
            return

        embed = discord.Embed(
            title=f"🏛️ Welcome to the Gates of Olympus, {member.display_name}!",
            description=(
                "A new mortal approaches the halls of the gods... 🌠\n\n"
                "Click the button below for a **private tour** of the server. "
                "Only you will see it, and it takes about a minute."
            ),
            color=GOLD,
        )
        embed.set_thumbnail(url=member.display_avatar.url)

        await channel.send(
            content=member.mention,
            embed=embed,
            view=WelcomeView(),
            allowed_mentions=discord.AllowedMentions(users=[member]),
        )


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Welcome(bot))
