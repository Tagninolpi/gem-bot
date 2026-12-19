"""Builds the tour embeds from data/channels.json."""

import json
from pathlib import Path

import discord

GOLD = 0xD9A441
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "channels.json"


def load_guide() -> dict:
    with DATA_FILE.open(encoding="utf-8") as f:
        return json.load(f)


def total_pages(guide: dict) -> int:
    """Intro page + one page per category."""
    return len(guide["categories"]) + 1


def channel_ref(channel: dict) -> str:
    """Clickable channel mention if the ID is filled in, plain name otherwise."""
    channel_id = channel.get("id", 0)
    return f"<#{channel_id}>" if channel_id else f"**#{channel['name']}**"


def build_page(guide: dict, index: int) -> discord.Embed:
    total = total_pages(guide)

    if index == 0:
        intro = guide["intro"]
        embed = discord.Embed(title=intro["title"], description=intro["description"], color=GOLD)
    else:
        category = guide["categories"][index - 1]
        blocks = [
            f"{ch['emoji']} {channel_ref(ch)}\n{ch['description']}" for ch in category["channels"]
        ]
        description = category["description"] + "\n\n" + "\n\n".join(blocks)
        embed = discord.Embed(
            title=f"{category['emoji']} {category['name']}",
            description=description,
            color=GOLD,
        )

    embed.set_footer(text=f"Step {index + 1}/{total}")
    return embed


def build_outro(guide: dict) -> discord.Embed:
    outro = guide["outro"]
    return discord.Embed(title=outro["title"], description=outro["description"], color=GOLD)
