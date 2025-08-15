from aiogram import Bot, Dispatcher, types
from aiogram.types import Message
from aiogram.utils import executor

# Bu yerga BotFather bergan tokenni yozamiz
API_TOKEN = "8244721109:AAHqIvR5d7VhVrvDl-HXvLRT0ECll3Km7E4"

# Bot va Dispatcher yaratamiz
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# /start komandasi uchun handler
@dp.message_handler(commands=['start'])
async def start_command(message: Message):
    await message.answer("Salom! Men yangi Aiogram botman 🤖")


# Oddiy matn javobi
@dp.message_handler()
async def echo(message: Message):
    await message.answer(f"Siz yozdingiz: {message.text}")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)