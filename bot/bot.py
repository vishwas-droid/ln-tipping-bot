import discord
from discord.ext import commands
from bot.commands import setup

bot = commands.Bot(command_prefix="/")

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

setup(bot)
bot.run("YOUR_DISCORD_TOKEN")

