# UsdPredictBot
A lightweight Telegram bot that returns the **free-market** USD price in Iranian Rial (IRR).

## Features
- Real-time scraping from tgju.org (free-market rate)
- Simple `/price` command
- Deployed 24/7 on Render (free tier)

## Usage
1. Start the bot: [t.me/usdpredict_bot](https://t.me/usdpredict_bot)
2. Send `/price` and receive the latest USD price.

## Local Setup
```bash
git clone https://github.com/Abolfazlmoradi82/UsdPredictBot.git
cd UsdPredictBot
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
python bot.py




Environment Variables
TOKEN – Your Telegram bot token (replace in bot.py)
Tech Stack
Python 3.8+
python-telegram-bot
BeautifulSoup
Render (hosting)