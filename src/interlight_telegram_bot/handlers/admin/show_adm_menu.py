import textwrap

from aiogram import (F, types)
from aiogram.types import (InlineKeyboardButton, InlineKeyboardMarkup)
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.interlight_telegram_bot.database import async_session
from src.interlight_telegram_bot.database.models import User
from src.interlight_telegram_bot.menu import (
    FringeProgramMenu, MainMenu, admin_menu, main_menu)
from src.interlight_telegram_bot.routers import (admin_router, user_router)


@admin_router.message(F.text == MainMenu.ADMIN.value)
async def show_adm_menu_handler(message: types.Message):
    await message.answer(
        "Администрирование:",
        reply_markup=admin_menu()
    )
