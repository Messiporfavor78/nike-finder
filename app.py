import os
import discord

TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Nike Finder connecté : {client.user}")
    channel = client.get_channel(int(CHANNEL_ID))
    if channel:
        await channel.send("🟢 Nike Finder est connecté !")

client.run(TOKEN)
