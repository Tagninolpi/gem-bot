"""Status feature: announce in a channel when the bot comes online."""

import logging

import discord
from discord.ext import commands

import config

log = logging.getLogger(__name__)


class Status(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        self._announced = False

    @commands.Cog.listener()
    async def on_ready(self) -> None:
        # on_ready can fire again after a reconnect, so only announce once per start.
        if self._announced:
            return
        self._announced = True

        channel = self.bot.get_channel(config.STATUS_CHANNEL_ID)
        if not isinstance(channel, discord.abc.Messageable):
            log.warning("Status channel %s not found", config.STATUS_CHANNEL_ID)
            return

        embed = discord.Embed(
            title="🟢 The gates are open!",
            description="The bot is online and ready to welcome new mortals.",
            color=0x57F287,
        )
        await channel.send(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Status(bot))
