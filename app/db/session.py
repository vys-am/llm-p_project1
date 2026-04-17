# SQLite и подключение

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.core.config import settings

# подключение для SQLite
DATABASE_URL = f"sqlite+aiosqlite:///{settings.SQLITE_PATH}"

# echo=True - вывожу в консоль отладку, если False тогда без консоли 
engine = create_async_engine(
    DATABASE_URL,
    echo=True,
    connect_args={"check_same_thread": False}  # Необходимо для SQLite
)

# сессии
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)