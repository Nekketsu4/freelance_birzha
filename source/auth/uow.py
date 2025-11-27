from typing import AsyncContextManager, Protocol

from sqlalchemy.ext.asyncio import AsyncSession

from .repositories import IAuthUserRepository
from source.customers.repositories import ICustomersRepository
from source.freelancers.repositories import IFreelancersRepository


class IAuthUserUOW(AsyncContextManager["IAuthUserUOW"], Protocol):
    session: AsyncSession

    async def commit(self) -> None:
        pass

    async def rollback(self) -> None:
        pass

    @property
    def auth_users(self) -> IAuthUserRepository:
        pass

    @property
    def freelancers(self) -> IFreelancersRepository:
        pass

    @property
    def customers(self) -> ICustomersRepository:
        pass
