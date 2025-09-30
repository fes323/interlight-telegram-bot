import os
import pathlib

from sqlalchemy.ext.asyncio import (
    AsyncSession, async_sessionmaker, create_async_engine)
from sqlalchemy.orm import declarative_base

print("Рабочий каталог:", os.getcwd())
DB_PATH = pathlib.Path(__file__).parent / "interlight.db"
engine = create_async_engine(f"sqlite+aiosqlite:///{DB_PATH}")
Base = declarative_base()
async_session = async_sessionmaker(engine, expire_on_commit=False)
