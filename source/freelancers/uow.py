from typing import AsyncContextManager, Protocol

from sqlalchemy.ext.asyncio import AsyncSession

from .repositories import IFreelancersRepository


class IFreelancersUOW(AsyncContextManager["IFreelancersUOW"], Protocol):
    """Unit of Work interface for freelancers scope.

    This follows the same pattern as users.uow.IUsersUOW but scoped to
    freelancers only. It is intentionally a Protocol so it can be satisfied by
    the generic UoW factory used in users.dependencies.
    """

    session: AsyncSession

    async def commit(self) -> None: ...

    async def rollback(self) -> None: ...

    @property
    def freelancers(self) -> IFreelancersRepository: ...
