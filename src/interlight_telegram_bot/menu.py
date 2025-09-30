from enum import Enum

from aiogram.utils.keyboard import ReplyKeyboardBuilder


class MainMenu(str, Enum):
    ABOUT = '🏢 О выставке'
    CONTACT = '📞 Контакты'
    PLACE = '📍 Место проведения'
    NOTIFICATIONS = '🔔 Настройки уведомлений'
    FRINGE_PROGRAM = '🗂️ Деловая программа'
    REGISTRATION = '🎟️ Получить билет'
    ADMIN = '🛠️ Администрирование'


class FringeProgramMenu(str, Enum):
    OCTOBER21 = '21 октября'
    OCTOBER22 = '22 октября'
    OCTOBER23 = '23 октября'
    OCTOBER24 = '24 октября'
    IDA = 'Interlight Design Academy'
    BACK = '⬅️ Назад'


class AdminMenu(str, Enum):
    MAILING = "📢 Рассылка"
    BACK = '⬅️ Назад'


def main_menu(is_admin: bool = False):
    main_builder = ReplyKeyboardBuilder()
    main_builder.button(text=MainMenu.ABOUT.value)
    main_builder.button(text=MainMenu.CONTACT.value)
    main_builder.button(text=MainMenu.PLACE.value)
    main_builder.button(text=MainMenu.NOTIFICATIONS.value)
    main_builder.button(text=MainMenu.FRINGE_PROGRAM.value)
    main_builder.button(text=MainMenu.REGISTRATION.value)
    btn_counts = [2, 2, 1]
    if is_admin:
        main_builder.button(text=MainMenu.ADMIN.value)
        btn_counts.append(1)
    main_builder.adjust(*btn_counts)
    return main_builder.as_markup(resize_keyboard=True)


def fringe_program_menu():
    fringe_builder = ReplyKeyboardBuilder()
    fringe_builder.button(text=FringeProgramMenu.OCTOBER21.value)
    fringe_builder.button(text=FringeProgramMenu.OCTOBER22.value)
    fringe_builder.button(text=FringeProgramMenu.OCTOBER23.value)
    fringe_builder.button(text=FringeProgramMenu.OCTOBER24.value)
    fringe_builder.button(text=FringeProgramMenu.IDA.value)
    fringe_builder.button(text=FringeProgramMenu.BACK.value)
    fringe_builder.adjust(2, 2, 1, 1)
    return fringe_builder.as_markup(resize_keyboard=True)


def admin_menu():
    admin_builder = ReplyKeyboardBuilder()
    admin_builder.button(text=AdminMenu.MAILING.value)
    admin_builder.button(text=AdminMenu.BACK.value)
    admin_builder.adjust(1, 1)
    return admin_builder.as_markup(resize_keyboard=True)
