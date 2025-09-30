from typing import Optional

from sqlalchemy import (Column, Integer, String)
from sqlalchemy.orm import (Mapped, declarative_base, mapped_column, validates)

from src.interlight_telegram_bot.database import Base

# Определяем модель (таблицу)


class User(Base):
    __tablename__ = 'user'

    ROLE_ADMIN = "admin"
    ROLE_EDITOR = "editor"
    ROLE_VISITOR = "visitor"
    ROLE_EXPONENT = "exponent"

    id: Mapped[int] = mapped_column(primary_key=True)
    role: Mapped[str] = mapped_column(
        String(20), nullable=False, default=ROLE_VISITOR
    )

    email: Mapped[Optional[str]] = mapped_column(
        String(60), nullable=True, unique=True)
    phone: Mapped[Optional[str]] = mapped_column(
        String(20), nullable=True, unique=True)

    notifications: Mapped[bool] = mapped_column(default=True)

    first_name: Mapped[Optional[str]] = mapped_column(
        String(25), nullable=True)
    second_name: Mapped[Optional[str]] = mapped_column(
        String(25), nullable=True)
    last_name: Mapped[Optional[str]] = mapped_column(String(25), nullable=True)

    @validates('role')
    def validate_role(self, key, value):
        if value not in (self.ROLE_ADMIN, self.ROLE_EDITOR, self.ROLE_VISITOR, self.ROLE_EXPONENT):
            raise ValueError(f"Invalid role: {value}")
        return value

    def __repr__(self) -> str:
        return f"User(id={self.id!r}, first_name={self.first_name!r}, last_name={self.last_name!r}, notifications={self.notifications!r})"
