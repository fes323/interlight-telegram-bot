import asyncio
import logging
import os
import pathlib

from aiogram import Bot
from aiogram.methods.delete_webhook import DeleteWebhook
from aiogram.types import BotCommand
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from dotenv import load_dotenv

from src.interlight_telegram_bot.database import (Base, engine)
from src.interlight_telegram_bot.dp import dp
from src.interlight_telegram_bot.handlers.admin import (cancel_mailing, confirm_and_send, mailing_collect,
                                                        show_adm_menu_handler, start_mailing)
from src.interlight_telegram_bot.handlers.user import (about_handler, contacts_handler, disable_notifications,
                                                       enable_notifications, fringe_program_handler, ida_handler,
                                                       notification_handler, october21_handler, october22_handler,
                                                       october23_handler, october24_handler, place_handler,
                                                       registation_handler, start_handler)

BASE_DIR = pathlib.Path(__file__).parent

env_path = BASE_DIR / ".env"


load_dotenv(dotenv_path=env_path)

TOKEN = os.environ.get('BOT_KEY', None)

logging.basicConfig(level=logging.INFO)


bot = Bot(token=TOKEN)


async def _main_async():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    # Удаляет очередь команд (необработанных сообщений) перед запуском бота.
    await bot(DeleteWebhook(drop_pending_updates=True))
    await dp.start_polling(bot, drop_pending_updates=True)


def main():
    asyncio.run(_main_async())
