from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils import executor

from tugma import API_TOKEN

# API_TOKEN = "TOKENNI_BU_YERGA_YOZ"

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# --- REPLY MENUS (oldingi koddan) ---
menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="ℹ️ Info"), KeyboardButton(text="📞 Kontakt")],
        [KeyboardButton(text="🖼 Rasm yuborish"), KeyboardButton(text="🔘 Inline menu")],
    ],
    resize_keyboard=True
)

@dp.message_handler(commands=['start'])
async def start_command(message: Message):
    await message.answer("Salom! Tugmalardan birini tanlang 👇", reply_markup=menu)

# Reply tugmalar handlerlari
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

# --- INLINE TUGMALAR ---
@dp.message_handler(text="🔘 Inline menu")
async def inline_menu_handler(message: Message):
    inline_kb = InlineKeyboardMarkup(row_width=2)
    inline_kb.add(
        InlineKeyboardButton(text="✅ Like", callback_data="like"),
        InlineKeyboardButton(text="❌ Dislike", callback_data="dislike"),
    )
    inline_kb.add(
        InlineKeyboardButton(text="🌐 Saytga o‘tish", url="https://google.com")
    )

    await message.answer("Quyidagi tugmalardan birini bosing 👇", reply_markup=inline_kb)

# Callbacklarni ishlovchi qism
@dp.callback_query_handler(lambda c: c.data in ["like", "dislike"])
async def process_callback(callback_query: types.CallbackQuery):
    if callback_query.data == "like":
        await callback_query.answer("👍 Sizga yoqdi!")
    elif callback_query.data == "dislike":
        await callback_query.answer("👎 Sizga yoqmadi!")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)