from db.store import get_balance, add_balance
from lightning.invoice import create_invoice, invoice_to_string

def setup(bot):

    @bot.command()
    async def balance(ctx):
        bal = get_balance(str(ctx.author.id))
        await ctx.send(f"Balance: {bal} sats")

    @bot.command()
    async def deposit(ctx, amount: int):
        invoice = create_invoice(amount, f"deposit:{ctx.author.id}")
        await ctx.send(invoice_to_string(invoice))

    @bot.command()
    async def tip(ctx, user, amount: int):
        sender = str(ctx.author.id)
        receiver = user.strip("<@!>")

        if get_balance(sender) < amount:
            await ctx.send("Not enough balance")
            return

        add_balance(sender, -amount)
        add_balance(receiver, amount)
        await ctx.send(f"Sent {amount} sats ⚡")

