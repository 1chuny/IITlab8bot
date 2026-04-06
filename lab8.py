import telebot
import requests
from datetime import datetime, timezone

TOKEN = 'token'
bot = telebot.TeleBot(TOKEN)

# Адреса нашого локального Fluentd
FLUENTD_URL = 'http://127.0.0.1:8080/telegram.logs'

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    chat_id = message.chat.id
    text = message.text
    username = message.from_user.username or message.from_user.first_name or "Невідомий юзер"

    log_data = {
        "level": "INFO",
        "app": "Python_Telegram_Bot",
        "user": username,
        "action": "incoming_message",
        "message_text": text,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    try:
        response = requests.post(FLUENTD_URL, json=log_data)
        print(f"[+] Лог успішно відправлено: {username} написав \"{text}\"")
    except Exception as e:
        print(f"[-] Помилка відправки лога у Fluentd: {e}")

    bot.send_message(chat_id, f"Прийнято! Твоє повідомлення \"{text}\" вже летить у Kibana.")

print("Python Telegram-бот запущений і готовий перехоплювати повідомлення...")
bot.infinity_polling()