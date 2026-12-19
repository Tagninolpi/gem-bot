"""All settings in one place. Values come from environment variables (.env locally, Render dashboard online)."""

import os


TOKEN: str = os.environ["DISCORD_TOKEN"]
WELCOME_CHANNEL_ID: int = int(os.environ["WELCOME_CHANNEL_ID"])

# Render gives the port to listen on through the PORT variable.
PORT: int = int(os.getenv("PORT", "8080"))

# Set to "true" once you add slash commands in a future cog.
SYNC_COMMANDS: bool = os.getenv("SYNC_COMMANDS", "false").lower() == "true"


STATUS_CHANNEL_ID: int = int(os.getenv("STATUS_CHANNEL_ID") or WELCOME_CHANNEL_ID)
