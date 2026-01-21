# bot/bot.py

import os
import discord
from discord.ext import commands
from bot.config import COMMAND_PREFIX

# ---- REQUIRED INTENTS ----
intents = discord.Intents.default()
intents.message_content = True  # VERY IMPORTANT

bot = commands.Bot(
    command_prefix=COMMAND_PREFIX,
    intents=intents
)

# ---- LOAD MODULES ----
from bot.commands import setup as setup_commands
from bot.errors import setup as setup_errors

setup_commands(bot)
setup_errors(bot)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

bot.run(os.getenv("DISCORD_TOKEN"))

