import os
from threading import Thread
from flask import Flask
import telebot

BOT_TOKEN = os.environ.get("BOT_TOKEN", "PASTE_YOUR_BOT_TOKEN_HERE")
BRAND_NAME = "ChakPulse"

bot = telebot.TeleBot(BOT_TOKEN)
app = Flask(__name__)


@app.route("/")
def home():
  return f"{BRAND_NAME} is running."


@bot.message_handler(commands=["start"])
def start(message):
  bot.reply_to(message, f"Welcome to {BRAND_NAME}!")


def run_web():
  port = int(os.environ.get("PORT", 10000))
  app.run(host="0.0.0.0", port=port)


if __name__ == "__main__":
  Thread(target=run_web, daemon=True).start()
  bot.infinity_polling(skip_pending=True)
