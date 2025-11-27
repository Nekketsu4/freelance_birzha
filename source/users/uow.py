from typing import AsyncContextManager, Optional, Protocol

from sqlalchemy.ext.asyncio import AsyncSession

from source.customers.repositories import ICustomersRepository
from source.freelancers.repositories import IFreelancersRepository

from .repositories import IUserRepository


class INotificationsRepository:
    # TODO: Реализовать при разработке интерфейса для репозитория уведомлений
    pass


class IUsersUOW(AsyncContextManager["IUsersUOW"], Protocol):
    session: AsyncSession

    async def commit(self) -> None: ...

    async def rollback(self) -> None: ...

    @property
    def users(self) -> IUserRepository: ...

    @property
    def freelancers(self) -> IFreelancersRepository: ...

    @property
    def customers(self) -> ICustomersRepository: ...

    @property
    def notifications(self) -> INotificationsRepository: ...


class UsersUOW:
    """Unit of Work for users"""

    def __init__(self, session: AsyncSession):
        self.session = session
        self._users: Optional[IUserRepository] = None
        self._freelancers: Optional[IFreelancersRepository] = None
        self._customers: Optional[ICustomersRepository] = None
        self._notifications: Optional[INotificationsRepository] = None

    async def __aenter__(self) -> "UsersUOW":
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        if exc_type:
            await self.session.rollback()
        else:
            await self.session.commit()
        await self.session.close()

    async def commit(self) -> None:
        await self.session.commit()

    async def rollback(self) -> None:
        await self.session.rollback()

    @property
    def users(self) -> IUserRepository:
        if self._users is not None:
            return self._users
        raise RuntimeError("Users repository not initialized")

    @property
    def freelancers(self) -> IFreelancersRepository:
        if self._freelancers is not None:
            return self._freelancers
        raise RuntimeError("Freelancers repository not initialized")

    @property
    def customers(self) -> ICustomersRepository:
        if self._customers is not None:
            return self._customers
        raise RuntimeError("Customers repository not initialized")

    @property
    def notifications(self) -> INotificationsRepository:
        if self._notifications is not None:
            return self._notifications
        raise RuntimeError("Notifications repository not initialized")
