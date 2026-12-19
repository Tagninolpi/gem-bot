"""Buttons for the welcome tour: the public 'Discover' button and the private step-by-step guide."""

import discord

from utils.embeds import build_outro, build_page, load_guide, total_pages


class WelcomeView(discord.ui.View):
    """Persistent button posted under the welcome message."""

    def __init__(self) -> None:
        super().__init__(timeout=None)

    @discord.ui.button(
        label="✨ Discover the server",
        style=discord.ButtonStyle.primary,
        custom_id="welcome:discover",
    )
    async def discover(self, interaction: discord.Interaction, button: discord.ui.Button) -> None:
        guide = load_guide()  # re-read each time so edits to channels.json apply without restart
        await interaction.response.send_message(
            embed=build_page(guide, 0),
            view=GuideView(interaction.user.id, guide),
            ephemeral=True,  # hidden to everyone except the person who clicked
        )


class GuideView(discord.ui.View):
    """Step-by-step tour: one page per category."""

    def __init__(self, user_id: int, guide: dict) -> None:
        super().__init__(timeout=900)
        self.user_id = user_id
        self.guide = guide
        self.index = 0
        self.total = total_pages(guide)
        self._sync_buttons()

    def _sync_buttons(self) -> None:
        last = self.index == self.total - 1
        self.back_button.disabled = self.index == 0
        self.next_button.label = "Finish ✅" if last else "Next ➡️"
        self.next_button.style = discord.ButtonStyle.success if last else discord.ButtonStyle.primary

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        return interaction.user.id == self.user_id

    @discord.ui.button(label="⬅️ Back", style=discord.ButtonStyle.secondary)
    async def back_button(self, interaction: discord.Interaction, button: discord.ui.Button) -> None:
        self.index = max(0, self.index - 1)
        self._sync_buttons()
        await interaction.response.edit_message(embed=build_page(self.guide, self.index), view=self)

    @discord.ui.button(label="Next ➡️", style=discord.ButtonStyle.primary)
    async def next_button(self, interaction: discord.Interaction, button: discord.ui.Button) -> None:
        if self.index >= self.total - 1:
            await interaction.response.edit_message(embed=build_outro(self.guide), view=None)
            self.stop()
            return
        self.index += 1
        self._sync_buttons()
        await interaction.response.edit_message(embed=build_page(self.guide, self.index), view=self)
