# bot/dispatcher.py

import time
from bot.config import (
    MIN_TIP_AMOUNT,
    MAX_TIP_AMOUNT,
    RATE_LIMIT_SECONDS,
)

_last_used = {}


class CommandDispatcher:
    @staticmethod
    def rate_limit(user_id: int) -> bool:
        now = time.time()
        last = _last_used.get(user_id, 0)

        if now - last < RATE_LIMIT_SECONDS:
            return False

        _last_used[user_id] = now
        return True

    # ---------- BASIC ----------
    @staticmethod
    async def handle_ping(ctx):
        await ctx.send("🏓 **Pong!**")

    @staticmethod
    async def handle_help(ctx):
        await ctx.send(
            "**⚡ LN Tipping Bot Commands**\n\n"
            "`!ping` → check bot\n"
            "`!tip <amount>` → send sats\n"
            "`!balance` → view balance\n"
        )

    # ---------- TIPPING ----------
    @staticmethod
    async def handle_tip(ctx, amount):
        if not isinstance(amount, int):
            return await ctx.send("❌ Amount must be a number")

        if amount < MIN_TIP_AMOUNT:
            return await ctx.send("❌ Amount too small")

        if amount > MAX_TIP_AMOUNT:
            return await ctx.send("❌ Amount too large")

        # DEMO MODE
        await ctx.send(f"⚡ **Tip received:** `{amount}` sats (demo)")

    @staticmethod
    async def handle_balance(ctx):
        await ctx.send("💰 **Balance:** 1000 sats (demo)")

