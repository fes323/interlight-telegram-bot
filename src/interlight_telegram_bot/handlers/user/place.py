import textwrap

from aiogram import (F, types)
from aiogram.types import (InlineKeyboardButton, InlineKeyboardMarkup)

from src.interlight_telegram_bot.menu import MainMenu
from src.interlight_telegram_bot.routers import user_router


@user_router.message(F.text == MainMenu.PLACE.value)
async def place_handler(message: types.Message):
    text = textwrap.dedent("""
        📍 <b>Место проведения</b>

        🏢 <b>МВЦ «Крокус–Экспо»</b>
        🏛 Павильон 2
        🚪 Залы: 5, 8

        <b>Адрес:</b>
        Московская область, Красногорский район,
        г. Красногорск, ул. Международная, д. 18,
        МВЦ «Крокус Экспо», павильон 2.

        🚇 <b>Проезд на общественном транспорте</b>
        Станция метро <b>«Мякинино»</b> — первый вагон из центра, выход к МВЦ «Крокус Экспо».

        🚗 <b>Проезд на автомобиле</b>:
        • По внешней стороне МКАД (66 км) — съезд на территорию «Крокус Сити» после Волоколамского шоссе, указатель «Крокус Сити».
        • По внутренней стороне МКАД (66 км) — съезд под мост перед Волоколамским шоссе, указатель «Крокус Сити».

        🅿️ <i>Парковка на территории МВЦ «Крокус Экспо» бесплатная.</i>

        <b>📅  Даты проведения:</b> 21-24 октября 2025
        <b>📌  Место проведения:</b> Москва, Крокус Экспо, павильон 2. залы: 5, 8
    """).strip()

    inline_kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🗺️ Построить маршрут (Яндекс карты)",
                    url="https://yandex.ru/maps/-/CLuBVV9q"
                )
            ]
        ]
    )

    await message.answer(
        text,
        parse_mode="HTML",
        disable_web_page_preview=True,
        reply_markup=inline_kb
    )
