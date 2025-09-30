import textwrap

from aiogram import (F, types)
from aiogram.types import (InlineKeyboardButton, InlineKeyboardMarkup)

from src.interlight_telegram_bot.menu import (
    FringeProgramMenu, MainMenu, fringe_program_menu)
from src.interlight_telegram_bot.routers import user_router


@user_router.message(F.text == MainMenu.FRINGE_PROGRAM.value)
async def fringe_program_handler(message: types.Message):

    text = textwrap.dedent("""
    В рамках <b>Interlight | Smart City & Home</b> (Intelligent Building) традиционно проходит насыщенная 
    деловая программа для дизайнеров, архитекторов, урбанистов, проектировщиков, светодизайнеров и 
    светотехников, электромонтажников, инженеров, интеграторов, девелоперов и инвесторов. \n
    Выберите день для отображения деловой программы.
    """).strip()

    await message.answer(text=text, reply_markup=fringe_program_menu(), parse_mode="HTML", disable_web_page_preview=True)


@user_router.message(F.text == FringeProgramMenu.OCTOBER21.value)
async def october21_handler(message: types.Message):
    text = textwrap.dedent("""
        🗓 <b>21 октября</b>

        🕚 <b>11:00-14:15</b>
        💡 <b>LED FORUM</b>
        🏛 Павильон 2, зал 8
        📈 Рынок светотехники 2025-2026

        🆕 <b>Light + Smart Practicum</b>
        🏛 Павильон 2, зал 8
        🏗 «Архитектура и ландшафт». Практические мастер-классы для архитекторов, дизайнеров, светодизайнеров
        <a href='https://interlight-building.ru/lightpracticum' target='_blank'>Подробнее</a>

        🕒 <b>15:00-16:00</b>
        🔎 <b>Авторский тур по выставке для дизайнеров</b>
        👩‍🎨 Куратор — Надежда Лашку, основатель и ведущий дизайнер дизайн-бюро LASHKU-DESIGN. Вход — только по предварительной регистрации
        <a href='https://interlight-building.ru/tech-tour' target='_blank'>Подробнее</a>

        🕒 <b>15:00-18:00</b>
        🏙 <b>Форум «Умный и безопасный город»</b>
        🏛 Павильон 2, зал 8
        🌏 Перспективы развития умных и безопасных городов в России и мире, реализованные проекты, планы и запросы по внедрению технологий
        <a href='https://interlight-building.ru/smartcity' target='_blank'>Подробнее</a>
    """).strip()
    await message.answer(
        text,
        reply_markup=fringe_program_menu(),
        parse_mode="HTML",
        disable_web_page_preview=True
    )


@user_router.message(F.text == FringeProgramMenu.IDA.value)
async def ida_handler(message: types.Message):
    text = textwrap.dedent("""
        🗓 <b>21 - 23 октября</b>

        🎓 <b>Interlight Design Academy</b>
        Открытая образовательная площадка для архитекторов, дизайнеров, светодизайнеров и урбанистов
        🏛 Где: Павильон 2, зал 5
        🖼 Тема: Интерьер
        <a href='https://interlight-building.ru/ida' target='_blank'>Подробная программа</a>

    """).strip()

    # Создаем инлайн клавиатуру с одной кнопкой-ссылкой
    inline_kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Зарегистрироваться",
                    url="https://online.gefera.ru/?EXHIBITION_ID=14360968&pcode=IL25-H8XYP"
                )
            ]
        ]
    )
    # 1. Сообщение с инлайн кнопкой
    await message.answer(
        text,
        reply_markup=inline_kb,
        parse_mode="HTML",
        disable_web_page_preview=True
    )


@user_router.message(F.text == FringeProgramMenu.OCTOBER22.value)
async def october22_handler(message: types.Message):
    text = textwrap.dedent("""
        🗓 <b>22 октября</b>

        🆕 <b>Light + Smart Practicum</b>
        🏛 Павильон 2, зал 8
        🏗 «Интерьер, философия, искусство». Практические мастер-классы для архитекторов, дизайнеров, светодизайнеров
        <a href='https://interlight-building.ru/ida'>Подробнее</a>

        ✨ <b>Креативный потенциал России: свет, архитектура, дизайн, производство</b>
        🏛 Павильон 2, зал 8
        🤝 Соорганизатор — «Парки России»
        🏛 Официальный обход выставки
        💬 <b>Пленарное заседание «Россия будущего — страна развития»</b>
        🏗 Новые подходы к реализации инфраструктурных проектов
        💡 Культура инноваций и промышленный дизайн как драйверы креативной экономики
        <a href='https://interlight-building.ru/parkirussia'>Подробнее</a>

        🕧 <b>12:30-13:30</b>
        🏛 Тур по выставке для архитекторов
        🎫 Вход — только по предварительной регистрации
        <a href='https://interlight-building.ru/tech-tour'>Подробнее</a>

        ☕️ <b>Деловой завтрак «Спортобъект: Свет. Звук. Мультимедиа»</b>
        🏛 Павильон 2, конференц-зал J
        🤝 Соорганизаторы — холдинг «СБК. Спорт Бизнес Консалтинг» и выставка Light + Audio Tec
        <a href='https://interlight-building.ru/sports-facilities'>Подробнее</a>

        🕒 <b>15:00-16:00</b>
        🔎 <b>Авторский тур по выставке для дизайнеров интерьера</b>
        👩‍🎨 Куратор — Надежда Лашку, основатель и ведущий дизайнер дизайн-бюро LASHKU-DESIGN. Вход — только по предварительной регистрации
        <a href='https://interlight-building.ru/tech-tour'>Подробнее</a>
    """).strip()
    await message.answer(
        text,
        reply_markup=fringe_program_menu(),
        parse_mode="HTML",
        disable_web_page_preview=True
    )


@user_router.message(F.text == FringeProgramMenu.OCTOBER23.value)
async def october23_handler(message: types.Message):
    text = textwrap.dedent("""
        🗓 <b>23 октября</b>

        🕥 <b>10:30–11:30</b>
        🥐 <b>Бизнес-завтрак для девелоперов</b>
        🏛 Павильон 2, зал 8
        🔒 Закрытое мероприятие для девелоперов

        🕚 <b>11:30–12:30</b>
        🏛 Тур по выставке для девелоперов
        🎫 Вход — только по предварительной регистрации
        <a href='https://interlight-building.ru/tech-tour'>Подробнее</a>

        🆕 <b>Light + Smart Practicum</b>
        🏛 Павильон 2, зал 8
        🛠 Практические мастер-классы для электромонтажников

        🕐 <b>13:00–17:30</b>
        🤖 <b>Intelligent Tech Forum</b>
        🏛 Павильон 2, зал 8
        🏙 <i>13:00–15:00</i> Умный ЖК: от домашней автоматизации к умному городу
        💡 <i>15:30–17:30</i> Освещение в ЖК: лайфхаки и ошибки
        <a href='https://interlight-building.ru/itf/'>Подробнее</a>

        🕐 <b>13:00–14:00</b>
        🏛 Тур по выставке для электромонтажников
        🎫 Вход — только по предварительной регистрации
        <a href='https://interlight-building.ru/tech-tour'>Подробнее</a>

        🕑 <b>14:00–17:00</b>
        💡 <b>Конференция «Светотехника: интеграция науки, образования и бизнеса — модный тренд или объективная необходимость?»</b>
        🏛 Павильон 2, зал J

        🕒 <b>15:00–16:00</b>
        🔎 <b>Авторский тур для дизайнеров интерьера</b>
        👩‍🎨 Куратор — Надежда Лашку, основатель и ведущий дизайнер дизайн-бюро LASHKU-DESIGN. Вход — только по предварительной регистрации
        <a href='https://interlight-building.ru/tech-tour'>Подробнее</a>
    """).strip()
    await message.answer(
        text,
        reply_markup=fringe_program_menu(),
        parse_mode="HTML",
        disable_web_page_preview=True
    )


@user_router.message(F.text == FringeProgramMenu.OCTOBER24.value)
async def october24_handler(message: types.Message):
    text = textwrap.dedent("""
        🗓 <b>24 октября</b>

        💼 <b>Interlight Business Talks</b>
        🏛 Павильон 2, зал 8
        👔 Мероприятие для топ-менеджеров свето- и электротехнических компаний и ритейла
        <a href='https://interlight-building.ru/interlight-business-talks'>Подробнее</a>

        🌍 <b>Международный научно-технический конкурс-конференция «Молодые светотехники»</b>
        🏛 Павильон 2, зал 5

        🕚 <b>11:00–14:00</b>
        🆕 <b>Light + Smart Practicum</b>
        🏛 Павильон 2, зал 8
        🏠 Умный дом: от идеи до реализации. Практические мастер-классы для интеграторов
        <a href='https://interlight-building.ru/smartpracticum'>Подробнее</a>
    """).strip()
    await message.answer(
        text,
        reply_markup=fringe_program_menu(),
        parse_mode="HTML",
        disable_web_page_preview=True
    )
