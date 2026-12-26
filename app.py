
import os
import discord
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")

if not TOKEN or not CHANNEL_ID:
    raise RuntimeError(
        "DISCORD_TOKEN ou CHANNEL_ID introuvable. "
        "Vérifie le fichier .env."
    )

intents = discord.Intents.default()
client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f"Nike Finder connecté : {client.user}")

    channel = client.get_channel(int(CHANNEL_ID))

    if channel:
        await channel.send(
            "🟢 Nike Finder est connecté !\n"
            "Filtres prévus : Nike Tech / Nike Running — 40 € maximum."
        )
    else:
        print("Salon Discord introuvable.")


client.run(TOKEN)

