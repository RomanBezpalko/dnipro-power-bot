
import os
import time
import requests
from datetime import datetime
import telebot

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

bot = telebot.TeleBot(BOT_TOKEN)

last_text = None

def get_dtek_schedule():
    try:
        url = "https://www.dtek-dnem.com.ua/ua/shutdowns"
        r = requests.get(url, timeout=15)
        return r.text
    except Exception as e:
        return None

def check_changes():
    global last_text
    text = get_dtek_schedule()
    if not text:
        return

    if last_text is None:
        last_text = text
        bot.send_message(CHAT_ID, "✅ Бот запущен и отслеживает график ДТЕК (группа 1.2, Днепр)")
        return

    if text != last_text:
        bot.send_message(CHAT_ID, "⚠️ ДТЕК изменил график отключений для группы 1.2")
        last_text = text

def main():
    bot.send_message(CHAT_ID, "🤖 Power Alert Bot активирован 24/7")
    while True:
        check_changes()
        time.sleep(120)

if __name__ == "__main__":
    main()
