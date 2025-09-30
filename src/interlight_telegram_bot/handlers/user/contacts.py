import textwrap

from aiogram import (F, types)
from aiogram.filters import Command

from src.interlight_telegram_bot.menu import MainMenu
from src.interlight_telegram_bot.routers import user_router


@user_router.message(F.text == MainMenu.CONTACT.value)
async def contacts_handler(message: types.Message):
    text = textwrap.dedent("""
    📞 <b>Мы всегда готовы помочь вам по всем вопросам, связанным с выставкой</b>

    👩‍💼 <b>Анна Гончарова</b>
    Коммерческий директор Гефера Медиа
    📱 +7 495 649 87 75, доб. 121
    ✉️ <a href="mailto:anna.goncharova@gefera.ru">anna.goncharova@gefera.ru</a>

    👩‍💼 <b>Анастасия Колпащикова</b>
    Директор выставки
    📱 +7 495 649 87 75, доб. 129
    ✉️ <a href="mailto:anastasia.kolpaschikova@gefera.ru">anastasia.kolpaschikova@gefera.ru</a>

    👩‍💼 <b>Юлия Жидовко</b>
    Менеджер по работе с ключевыми клиентами
    📱 +7 495 649 87 75, доб. 140
    ✉️ <a href="mailto:julia.zhidovko@gefera.ru">julia.zhidovko@gefera.ru</a>

    👩‍💼 <b>Алеся Попова</b>
    Менеджер по работе с корпоративными клиентами
    📱 +7 495 649 87 75, доб. 106
    ✉️ <a href="mailto:alesya.popova@gefera.ru">alesya.popova@gefera.ru</a>

    👩‍💼 <b>Татьяна Титова</b>
    Программный директор
    📱 +7 495 649 87 75, доб. 162
    ✉️ <a href="mailto:tatiana.titova@gefera.ru">tatiana.titova@gefera.ru</a>

    👩‍💼 <b>Татьяна Белова</b>
    Менеджер по маркетингу
    📱 +7 495 649 87 75, доб. 119
    ✉️ <a href="mailto:Tatiana.belova@gefera.ru">Tatiana.belova@gefera.ru</a>

    👩‍💼 <b>Наталья Петрик</b>
    Технический менеджер
    📱 +7 495 649 87 75, доб. 210
    ✉️ <a href="mailto:natalia.petrik@gefera.ru">natalia.petrik@gefera.ru</a>
    """).strip()
    await message.answer(
        text,
        parse_mode="HTML",
        disable_web_page_preview=True
    )
