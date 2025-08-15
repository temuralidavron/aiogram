from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, Message
from aiogram.utils import executor

API_TOKEN = "8244721109:AAHqIvR5d7VhVrvDl-HXvLRT0ECll3Km7E4"

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# Tugmalar yaratamiz
menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="ℹ️ Info"), KeyboardButton(text="📞 Kontakt")],
        [KeyboardButton(text="🖼 Rasm yuborish")],
    ],
    resize_keyboard=True # tugmalar kichik bo‘lib chiqadi
)

@dp.message_handler(commands=['start'])
async def start_command(message: Message):
    await message.answer("Salom! Tugmalardan birini tanlang 👇", reply_markup=menu)

@dp.message_handler(text="ℹ️ Info")
async def info_handler(message: Message):
    await message.answer("Bu mening info bo‘limim 📝")

@dp.message_handler(text="📞 Kontakt")
async def contact_handler(message: Message):
    await message.answer("Mening telefonim: +998 90 123 45 67")

@dp.message_handler(text="🖼 Rasm yuborish")
async def photo_handler(message: Message):
    await bot.send_photo(
        chat_id=message.chat.id,
        photo="https://picsum.photos/300/200",
        caption="Mana tasodifiy rasm 🖼"
    )

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)