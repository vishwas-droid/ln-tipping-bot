# bot/commands.py

from discord.ext import commands
from bot.dispatcher import CommandDispatcher


def setup(bot: commands.Bot):

    @bot.command()
    async def ping(ctx):
        if not CommandDispatcher.rate_limit(ctx.author.id):
            return await ctx.send("⏳ Slow down")

        await CommandDispatcher.handle_ping(ctx)

    @bot.command()
    async def tip(ctx, amount: int = None):
        if not CommandDispatcher.rate_limit(ctx.author.id):
            return await ctx.send("⏳ Slow down")

        if amount is None:
            return await ctx.send("❌ Usage: `!tip <amount>`")

        await CommandDispatcher.handle_tip(ctx, amount)

    @bot.command()
    async def balance(ctx):
        if not CommandDispatcher.rate_limit(ctx.author.id):
            return await ctx.send("⏳ Slow down")

        await CommandDispatcher.handle_balance(ctx)

    # 👇 IMPORTANT: custom help command (NOT named "help")
    @bot.command(name="helpme")
    async def helpme(ctx):
        await CommandDispatcher.handle_help(ctx)

