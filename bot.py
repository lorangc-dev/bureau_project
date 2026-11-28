import sqlite3
import telebot
from telebot import types
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "Привет! Это бот Бюро находок. Выберите действие в меню ниже:",
    )


if __name__ == "__main__":
    print("Бот запущен...")
    bot.infinity_polling()