import textwrap

from aiogram import (F, types)
from aiogram.types import (InlineKeyboardButton, InlineKeyboardMarkup)

from src.interlight_telegram_bot.menu import MainMenu
from src.interlight_telegram_bot.routers import user_router


@user_router.message(F.text == MainMenu.REGISTRATION.value)
async def registation_handler(message: types.Message):
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🎟️ Получить бесплатный билет",
                    url="https://online.gefera.ru/?EXHIBITION_ID=14360968&pcode=IL25-N33NV"
                )
            ]
        ]
    )
    await message.answer(
        "Для регистрации нажмите кнопку ниже:",
        reply_markup=kb
    )
