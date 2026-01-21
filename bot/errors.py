# bot/errors.py

from discord.ext import commands


def setup(bot: commands.Bot):

    @bot.event
    async def on_command_error(ctx, error):

        if isinstance(error, commands.CommandNotFound):
            return await ctx.send("❌ Unknown command. Use `!help`")

        if isinstance(error, commands.BadArgument):
            return await ctx.send("❌ Invalid argument type")

        if isinstance(error, commands.MissingRequiredArgument):
            return await ctx.send("❌ Missing argument")

        # unexpected
        print("UNHANDLED ERROR:", error)
        await ctx.send("⚠️ Internal error")

