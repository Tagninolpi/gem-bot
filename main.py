"""Entry point: starts the bot, loads every cog, and serves /health for UptimeRobot."""

import logging
from pathlib import Path

import discord
from aiohttp import web
from discord.ext import commands

import config

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("gem-bot")

COGS_DIR = Path(__file__).resolve().parent / "cogs"


class GemBot(commands.Bot):
    def __init__(self) -> None:
        intents = discord.Intents.default()
        intents.members = True  # needed to see new members (enable it in the developer portal too)
        super().__init__(command_prefix=commands.when_mentioned, intents=intents)
        self._web_runner: web.AppRunner | None = None

    async def setup_hook(self) -> None:
        # Every .py file in cogs/ is a feature. Drop a new file in, restart, done.
        for file in sorted(COGS_DIR.glob("*.py")):
            if file.name.startswith("_"):
                continue
            await self.load_extension(f"cogs.{file.stem}")
            log.info("Loaded cog: %s", file.stem)

        if config.SYNC_COMMANDS:
            await self.tree.sync()
            log.info("Slash commands synced")

        await self._start_health_server()

    async def _start_health_server(self) -> None:
        app = web.Application()
        app.router.add_get("/", self._health)
        app.router.add_get("/health", self._health)
        self._web_runner = web.AppRunner(app)
        await self._web_runner.setup()
        site = web.TCPSite(self._web_runner, "0.0.0.0", config.PORT)
        await site.start()
        log.info("Health server listening on port %s", config.PORT)

    async def _health(self, request: web.Request) -> web.Response:
        return web.json_response({"status": "ok", "bot_ready": self.is_ready()})

    async def on_ready(self) -> None:
        log.info("Logged in as %s (%s)", self.user, self.user.id if self.user else "?")

    async def close(self) -> None:
        if self._web_runner is not None:
            await self._web_runner.cleanup()
        await super().close()


def main() -> None:
    bot = GemBot()
    bot.run(config.TOKEN, log_handler=None)


if __name__ == "__main__":
    main()
