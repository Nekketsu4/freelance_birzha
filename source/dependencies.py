from typing import AsyncGenerator

from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from source.a2_data.chats.chats_data_logic import ChatsData
from source.a2_data.orders.orders_data_logic import OrdersData
from source.a2_data.users.users_data_logic import CustomerData, UsersData
from source.core.config import settings

DATABASE_URL = settings.db.async_dsn
engine = create_async_engine(DATABASE_URL, echo=settings.db.echo)
async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session() as session:
        yield session


def get_user_data(session: AsyncSession = Depends(get_session)) -> UsersData:
    return UsersData(session)


def get_orders_data(
    session: AsyncSession = Depends(get_session),
) -> OrdersData:
    return OrdersData(session)


def get_chats_data(session: AsyncSession = Depends(get_session)) -> ChatsData:
    return ChatsData(session)


def get_customers_data(
    session: AsyncSession = Depends(get_session),
) -> CustomerData:
    return CustomerData(session)
