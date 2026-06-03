import asyncio

from aiogram import Bot
from aiogram import Dispatcher

from aiogram.filters import CommandStart
from aiogram.types import Message

from config import TOKEN
from menu import main_menu
from handlers import router

bot = Bot(token=TOKEN)

dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):

    await message.answer(
        "🎓 Добро пожаловать в бот-помощник студента МУИТ!",
        reply_markup=main_menu
    )

async def main():

    dp.include_router(router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())