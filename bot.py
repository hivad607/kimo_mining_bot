import asyncio
import json
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
import os

API_TOKEN = os.getenv("BOT_TOKEN")  # توکن رو از Render می‌گیریم

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

users = {}

def load_data():
    global users
    try:
        with open("users.json", "r") as f:
            users = json.load(f)
    except:
        users = {}

def save_data():
    with open("users.json", "w") as f:
        json.dump(users, f)

# دکمه‌ها
main_kb = ReplyKeyboardMarkup(resize_keyboard=True)
main_kb.add(KeyboardButton("⛏ Start Mining"))
main_kb.add(KeyboardButton("💰 Balance"))

@dp.message(commands=["start"])
async def start_cmd(message: types.Message):
    user_id = str(message.from_user.id)
    if user_id not in users:
        users[user_id] = {"points": 0}
        save_data()
    await message.answer(
        "👋 Welcome to *Kimo Mining Bot*!\n\nStart mining Kimo Points now ⛏",
        parse_mode="Markdown", reply_markup=main_kb
    )

@dp.message()
async def button_handler(message: types.Message):
    user_id = str(message.from_user.id)
    if message.text == "⛏ Start Mining":
        users[user_id]["points"] += 1
        save_data()
        await message.answer("✅ You mined 1 Kimo Point!")
    elif message.text == "💰 Balance":
        points = users[user_id]["points"]
        await message.answer(
            f"💎 Your balance: *{points} Kimo Points*",
            parse_mode="Markdown"
        )

async def main():
    load_data()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())