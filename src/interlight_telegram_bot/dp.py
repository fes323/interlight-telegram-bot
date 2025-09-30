from aiogram import Dispatcher

from src.interlight_telegram_bot.routers import (admin_router, user_router)

dp = Dispatcher()
dp.include_router(user_router)
dp.include_router(admin_router)
