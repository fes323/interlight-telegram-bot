import textwrap

from aiogram import (F, types)
from aiogram.filters import Command

from src.interlight_telegram_bot.menu import MainMenu
from src.interlight_telegram_bot.routers import user_router


@user_router.message(F.text == MainMenu.ABOUT.value)
async def about_handler(message: types.Message):
    text = textwrap.dedent(
        """
        Проект, объединяющий профессионалов в области освещения, автоматизации зданий, умного города, дома и систем безопасности со всего мира. На протяжении 30 лет существования выставка Interlight | Smart City & Home (Intelligent Building) прошла долгий путь и стала точкой сбора профессионалов из разных сфер.

        Выставка – этo эффективная платформа, где дизайнеры, архитекторы, урбанисты, проектировщики, инженеры, электромонтажники и интеграторы активно взаимодействуют с брендами.

        <b>Interlight | Smart City & Home</b> объединяет две смежные области: дизайн и технологии.

        Представляет возможность решить задачу по комплексному планированию оснащения зданий в одном месте и на одной площадке.
        Индивидуальный комфорт и выдающийся дизайн как никогда тесно связаны – выставка предоставляет возможность узнать больше о последних тенденциях дизайна, влиянии света на людей и влиянии цифровизации на комфортабельность пребывания в современном здании.
        """
    ).strip()
    await message.answer(
        text,
        parse_mode="HTML",
        disable_web_page_preview=True
    )
