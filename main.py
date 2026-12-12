
import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart
from dotenv import load_dotenv

from config import BOT_TOKEN

TOKEN = BOT_TOKEN

bot = Bot(token=9176728482:AAGEnZ_V3F6nXnMh0jPj26f5JVIQ4wY4iZE)
dp = Dispatcher()

keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔎 Username Check")],
        [KeyboardButton(text="📱 Проверка номера")],
        [KeyboardButton(text="🌐 Поиск открытых упоминаний")],
        [KeyboardButton(text="🛡 Проверка ссылки")],
        [KeyboardButton(text="ℹ️ Помощь")]
    ],
    resize_keyboard=True
)


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "👋 Добро пожаловать в SHADOW OSINT!\n\n"
        "Выбери нужный инструмент в меню ниже.",
        reply_markup=keyboard
    )


@dp.message(F.text == "🔎 Username Check")
async def username_check(message: Message):
    await message.answer(
        "Отправь публичный Telegram username "
        "в формате @username.\n\n"
        "Я помогу проверить доступную публичную информацию."
    )


@dp.message(F.text == "📱 Проверка номера")
async def phone_check(message: Message):
    await message.answer(
        "Отправь номер с кодом страны "
        "для проверки его формата."
    )


@dp.message(F.text == "🌐 Поиск открытых упоминаний")
async def mentions(message: Message):
    await message.answer(
        "Этот раздел предназначен для поиска "
        "публичных упоминаний организаций и открытых источников."
    )


@dp.message(F.text == "🛡 Проверка ссылки")
async def link_check(message: Message):
    await message.answer(
        "Отправь ссылку для предварительной проверки."
    )


@dp.message(F.text == "ℹ️ Помощь")
async def help_command(message: Message):
    await message.answer(
        "SHADOW OSINT — инструмент для работы "
        "с открытой информацией.\n\n"
        "Не отправляй чужие конфиденциальные данные."
    )


async def main():
    if not TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN!")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
