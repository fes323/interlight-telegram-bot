from sqlalchemy import select

from src.interlight_telegram_bot.database import async_session
from src.interlight_telegram_bot.database.models import User


async def is_admin_helper(message):
    async with async_session() as session:
        res = await session.execute(select(User).where(User.id == message.from_user.id))
        user = res.scalar_one_or_none()
        is_admin = user and user.role == User.ROLE_ADMIN
    return is_admin
