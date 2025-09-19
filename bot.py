# UsdPredictBot - Telegram bot
# Replies to /start and later to /price

from main import get_usd_price # import the function from main.py
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Telegram bot token
TOKEN = "7661117374:AAGJgnp8xXHGKbBq5Oh19LgGrzZy66o6qkg"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a welcome message when the user issues /start"""
    await update.message.reply_text("Hi! Send /price to get the latest USD price in IRR.")

async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Replay with the lastest USD price in IRR when user issues /price."""
    usd_price = get_usd_price()  # fetch USD price from main.py
    if usd_price:
        await update.message.reply_text(f"Current USD price: {usd_price:,} IRR")
    else:
        await update.message.replay_text("Soorry, couldn't fetch the price right now.")

if __name__ == "__main__":
    # Create the Telegram application and register and hanlers
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))     # /start command
    app.add_handler(CommandHandler("price", price))     # /price command

    print("Bot is running...")
    app.run_polling()   # Start the bot