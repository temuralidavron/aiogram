from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, Message
from aiogram.utils import executor
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters.state import State, StatesGroup
from aiogram.contrib.fsm_storage.memory import MemoryStorage

from tugma import API_TOKEN

# FSM ishlashi uchun xotira
storage = MemoryStorage()
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot, storage=storage)


# --- STATES ---
class Registration(StatesGroup):
    name = State()
    age = State()


# --- START COMMAND ---
@dp.message_handler(commands=['start'])
async def start_command(message: Message):
    await message.answer("Salom! Ro‘yxatdan o‘tish uchun /register bosing.")


# --- REGISTER COMMAND ---
@dp.message_handler(commands=['register'])
async def register_start(message: Message):
    await message.answer("Ismingizni kiriting:")
    await Registration.name.set()


# --- 1-STATE: NAME ---
@dp.message_handler(state=Registration.name)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)  # ismni saqlash
    await message.answer("Yoshingizni kiriting:")
    await Registration.age.set()


# --- 2-STATE: AGE ---
@dp.message_handler(state=Registration.age)
async def process_age(message: Message, state: FSMContext):
    await state.update_data(age=message.text)  # yoshni saqlash

    # Ma'lumotlarni olish
    data = await state.get_data()
    name = data.get("name")
    age = data.get("age")

    await message.answer(f"✅ Ro‘yxatdan o‘tdingiz!\nIsm: {name}\nYosh: {age}")

    await state.finish()  # FSM tugadi


if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)