from typing import AsyncContextManager, Protocol

from sqlalchemy.ext.asyncio import AsyncSession

from .repositories import ICustomersRepository


class ICustomersUOW(AsyncContextManager["ICustomersUOW"], Protocol):
    """Unit of Work interface for customers scope."""

    session: AsyncSession

    async def commit(self) -> None: ...

    async def rollback(self) -> None: ...

    @property
    def customers(self) -> ICustomersRepository: ...
