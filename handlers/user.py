from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import FSInputFile, Message

from lexicon.lexicon import LEXICON
from services.services import get_coin, get_current_time, get_qr, get_quote, get_roll

user_router = Router()


@user_router.message(CommandStart())
async def process_start_command(message: Message):
    await message.answer(text=LEXICON[message.text])


@user_router.message(Command(commands="help"))
async def process_help_command(message: Message):
    await message.answer(text=LEXICON[message.text])


@user_router.message(Command(commands="roll"))
async def process_roll_command(message: Message):
    await message.answer(text=get_roll())


@user_router.message(Command(commands="coin"))
async def process_coin_command(message: Message):
    await message.answer(text=get_coin())


@user_router.message(Command(commands="time"))
async def process_time_command(message: Message):
    await message.answer(text=get_current_time())


@user_router.message(Command(commands="quote"))
async def process_quote_command(message: Message, quotes: list):
    await message.answer(text=f"<blockquote>{get_quote(quotes)}</blockquote>")


@user_router.message(F.text[:3] == "/qr")
async def process_qr_command(message: Message):
    file_path = get_qr(message.text)

    await message.answer_photo(FSInputFile(file_path))
