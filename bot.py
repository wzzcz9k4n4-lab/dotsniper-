import discord
from discord import app_commands
import random
import os

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

@client.event
async def on_ready():
    await tree.sync()
    print(f"DotSniper online: {client.user}")

@tree.command(name="hunt3", description="Generate 3-character usernames")
async def hunt3(interaction: discord.Interaction):
    chars = "abcdefghijklmnopqrstuvwxyz0123456789"
    names = [
        "".join(random.choices(chars, k=3))
        for _ in range(20)
    ]
    await interaction.response.send_message(
        "\n".join(f"`{name}`" for name in names),
        ephemeral=True
    )

@tree.command(name="hunt4", description="Generate 4-character usernames")
async def hunt4(interaction: discord.Interaction):
    chars = "abcdefghijklmnopqrstuvwxyz0123456789"
    names = [
        "".join(random.choices(chars, k=4))
        for _ in range(20)
    ]
    await interaction.response.send_message(
        "\n".join(f"`{name}`" for name in names),
        ephemeral=True
    )

client.run(os.environ["DISCORD_TOKEN"])