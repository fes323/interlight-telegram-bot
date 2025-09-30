from aiogram import (F, types)
from aiogram.filters.callback_data import CallbackData
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import (State, StatesGroup)
from aiogram.types import (
    InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup)
from sqlalchemy import select

from src.interlight_telegram_bot.database import async_session
from src.interlight_telegram_bot.database.models import User
from src.interlight_telegram_bot.menu import (AdminMenu, admin_menu)
from src.interlight_telegram_bot.routers.admin_router import admin_router


class MailingStates(StatesGroup):
    waiting_for_content = State()
    confirm = State()


def get_mailing_confirm_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="✅ Отправить",
                                     callback_data="mailing_send"),
                InlineKeyboardButton(
                    text="❌ Отменить", callback_data="mailing_cancel"),
            ]
        ]
    )


@admin_router.message(F.text == AdminMenu.MAILING.value)
async def start_mailing(message: types.Message, state: FSMContext):
    await message.answer("Пришлите текст для рассылки, фото или видео.")
    await state.set_state(MailingStates.waiting_for_content)


@admin_router.message(MailingStates.waiting_for_content)
async def mailing_collect(message: types.Message, state: FSMContext):
    # Пока только одиночные сообщения
    await state.update_data(mailing_message=message)
    await message.answer(
        "Проверьте рассылку. Всё корректно?\n\nНажмите — Отправить или Отменить.",
        reply_markup=get_mailing_confirm_keyboard()
    )
    await state.set_state(MailingStates.confirm)


@admin_router.callback_query(F.data == "mailing_cancel", MailingStates.confirm)
async def cancel_mailing(callback: types.CallbackQuery, state: FSMContext):
    await callback.answer("Рассылка отменена!", show_alert=True)
    await state.clear()
    await callback.message.delete_reply_markup()  # убрать inline кнопки


@admin_router.callback_query(F.data == "mailing_send", MailingStates.confirm)
async def confirm_and_send(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    mailing_message = data["mailing_message"]

    # Получаем список user_id
    async with async_session() as session:
        users = (
            await session.execute(
                select(User.id).where(User.notifications == True)
            )
        ).scalars().all()

    sent = 0
    errors = 0
    for uid in users:
        try:
            if mailing_message.text:
                await callback.bot.send_message(uid, mailing_message.text)
            elif mailing_message.photo:
                await callback.bot.send_photo(uid, mailing_message.photo[-1].file_id, caption=mailing_message.caption)
            elif mailing_message.video:
                await callback.bot.send_video(uid, mailing_message.video.file_id, caption=mailing_message.caption)
            sent += 1
        except Exception:
            errors += 1

    await callback.answer("Рассылка завершена!", show_alert=True)
    await callback.message.answer(f"Рассылка отправлена {sent} пользователям. Ошибок: {errors}")
    await state.clear()
    await callback.message.delete_reply_markup()  # убрать inline кнопки
