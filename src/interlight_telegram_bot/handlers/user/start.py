import textwrap

from aiogram import (F, types)
from aiogram.types import (InlineKeyboardButton, InlineKeyboardMarkup)
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.interlight_telegram_bot.database import async_session
from src.interlight_telegram_bot.database.helpers import is_admin_helper
from src.interlight_telegram_bot.database.models import User
from src.interlight_telegram_bot.menu import (FringeProgramMenu, main_menu)
from src.interlight_telegram_bot.routers import user_router


@user_router.message(F.text.in_(['/start', FringeProgramMenu.BACK.value]))
async def start_handler(message: types.Message):

    async with async_session() as session:
        # Проверка, есть ли уже такой пользователь
        result = await session.execute(select(User).where(User.id == message.from_user.id))
        user = result.scalar_one_or_none()

        if not user:
            user = User(
                id=message.from_user.id,
                role=User.ROLE_VISITOR,
                first_name=message.from_user.first_name,
                last_name=message.from_user.last_name
            )
            session.add(user)
            await session.commit()

    welcomeText = textwrap.dedent('''
        Добро пожаловать!

        Лидирующий международный проект, объединяющий профессионалов в области освещения, автоматизации зданий, 
        умного города, дома и систем безопасности со всего мира. На протяжении 30 лет существования выставка 
        Interlight | Smart City & Home прошла долгий путь и стала точкой сбора профессионалов из разных сфер.

        <b>📅  Даты проведения:</b> 21-24 октября 2025
        <b>📌  Место проведения:</b> Москва, Крокус Экспо, павильон 2. залы: 5, 8
    ''').strip()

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

    # 1. Сообщение с приветствием и inline-кнопкой
    await message.answer(
        text=welcomeText,
        parse_mode='HTML',
        reply_markup=kb
    )

    # 2. Сообщение с вашей reply клавиатурой (меню)
    is_admin = await is_admin_helper(message)
    await message.answer(
        text="Выберите нужный раздел в меню ниже ⬇️",
        reply_markup=main_menu(is_admin)
    )
