from aiogram import Router
from aiogram.types import Message

other_router: Router = Router()


@other_router.message()
async def unknown_message(message: Message):
    await message.answer(
        text="Я не понимаю данную команду 🤔\nВозможно поможет справка - <b>/help</b>"
    )
