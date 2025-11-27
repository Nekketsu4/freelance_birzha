from typing import AsyncGenerator, Optional

from fastapi import Depends
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlmodel import Field, SQLModel

from source.core.config import settings


def get_async_engine() -> AsyncEngine:
    """Создает асинхронный движок SQLAlchemy"""
    return create_async_engine(
        settings.db.async_dsn,
        echo=settings.db.echo,
    )


async_engine = get_async_engine()

async_session = async_sessionmaker(
    async_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False,
)


async def get_async_db_session() -> AsyncGenerator[AsyncSession, None]:
    """Dependency для получения асинхронной сессии"""
    async with async_session() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


DbSession = Depends(get_async_db_session)


class BaseModel(SQLModel, table=False):
    """Основа для моделей сущностей в бд."""

    id: Optional[int] = Field(default=None, primary_key=True)

    @property
    def get_id(self) -> int:
        if self.id is None:
            raise ValueError("Object not saved to database")
        return self.id
