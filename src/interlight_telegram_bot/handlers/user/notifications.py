import textwrap

from aiogram import (F, types)
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import (State, StatesGroup)
from aiogram.types import (InlineKeyboardButton, InlineKeyboardMarkup)
from sqlalchemy import select

from interlight_telegram_bot.database.helpers.is_admin import is_admin_helper
from src.interlight_telegram_bot.database import async_session
from src.interlight_telegram_bot.database.models import User
from src.interlight_telegram_bot.menu import (MainMenu, main_menu)
from src.interlight_telegram_bot.routers import user_router


class NotificationState(StatesGroup):
    confirm = State()


class IsAdmin:
    IS_ADMIN: bool = False


@user_router.message(F.text == MainMenu.NOTIFICATIONS.value)
async def notification_handler(message: types.Message, state: FSMContext):
    text = textwrap.dedent("""
        <b>Настройка уведомлений</b>

        Вы можете включить или отключить получение массовых сообщений от бота.
        Мы уведомляем только о важных событиях выставки.

        ❌ - Уведомления отключены
        ✅ - Уведомления включены
    """).strip()

    IsAdmin.IS_ADMIN = await is_admin_helper(message)

    inline_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Включить", callback_data="notification_true"),
                InlineKeyboardButton(text="❌ Выключить",
                                     callback_data="notification_false")
            ]
        ]
    )

    await message.answer(
        text,
        parse_mode="HTML",
        disable_web_page_preview=True,
        reply_markup=inline_keyboard
    )
    await state.set_state(NotificationState.confirm)


@user_router.callback_query(F.data == "notification_true", NotificationState.confirm)
async def enable_notifications(callback: types.CallbackQuery, state: FSMContext):
    async with async_session() as session:
        result = await session.execute(
            select(User).where(User.id == callback.from_user.id)
        )
        user = result.scalar_one_or_none()
        if user:
            user.notifications = True
            await session.commit()
    await callback.message.answer(
        "Вы включили уведомления", reply_markup=main_menu(is_admin=IsAdmin.IS_ADMIN)
    )
    await state.clear()
    await callback.message.delete_reply_markup()


@user_router.callback_query(F.data == "notification_false", NotificationState.confirm)
async def disable_notifications(callback: types.CallbackQuery, state: FSMContext):
    async with async_session() as session:
        result = await session.execute(
            select(User).where(User.id == callback.from_user.id)
        )
        user = result.scalar_one_or_none()
        if user:
            user.notifications = False
            await session.commit()

    await callback.message.answer(
        "Вы отключили уведомления", reply_markup=main_menu(is_admin=IsAdmin.IS_ADMIN)
    )
    await state.clear()
    await callback.message.delete_reply_markup()
