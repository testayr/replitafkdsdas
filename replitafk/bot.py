# bot.py
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
import os
from flask import Flask
from threading import Thread

# --------------------------
# Flask мини-сервер
app = Flask('')

@app.route('/')
def home():
    return "Bot is alive"

def run():
    app.run(host='0.0.0.0', port=8080)

Thread(target=run).start()
# --------------------------

# --------------------------
# Telegram-бот
API_TOKEN = os.environ['API_TOKEN']  # Вставь токен через Secrets Replit

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def send_welcome(message: types.Message):
    await message.reply("Привет! Бот работает!")

@dp.message_handler(commands=['anime'])
async def send_anime(message: types.Message):
    # Пример списка аниме
    anime_list = ["Naruto", "One Piece", "Attack on Titan", "Jujutsu Kaisen"]
    await message.reply("\n".join(anime_list))

# Запуск бота
if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
