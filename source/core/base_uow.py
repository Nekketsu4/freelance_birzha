from contextlib import AbstractAsyncContextManager
from types import TracebackType
from typing import Any, Dict, Protocol, Type

from sqlalchemy.ext.asyncio import AsyncSession

from .base_repository import SQLAlchemyRepository


class IUOW(AbstractAsyncContextManager, Protocol):
    async def __aenter__(self) -> "IUOW": ...

    async def __aexit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None: ...

    async def commit(self) -> None: ...

    async def rollback(self) -> None: ...


class GenericUOW:
    """
    Базовый класс Unit of Work, предоставляющий доступ к репозиториям и
    управление транзакциями.
    """

    def __init__(
        self,
        session: AsyncSession,
        repositories: Dict[str, SQLAlchemyRepository],
    ):
        """
        Инициализирует экземпляр UoW.

        Parameters:
            session (AsyncSession): Асинхронная сессия SQLAlchemy.
            repositories (Dict[str, IRepository]): Словарь репозиториев, где
                ключ — имя репозитория, значение — класс репозитория.
        """
        self.session = session
        if repositories:
            self._repositories = {name: repo_cls(session) for name, repo_cls in repositories.items()}
            for name, repo in self._repositories.items():
                setattr(self.__class__, name, property(lambda self, r=repo: r))

    async def __aenter__(self) -> "GenericUOW":
        """Возвращает экземпляр UoW при входе в async контекстный менеджер."""
        return self

    async def __aexit__(
        self,
        exc_type: Type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        """Обрабатывает выход из асинхронного контекстного менеджера."""
        if exc_type is None:
            await self.commit()
        else:
            await self.rollback()
        await self.session.close()

    async def commit(self) -> None:
        """Выполняет фиксацию транзакции."""
        await self.session.commit()

    async def rollback(self) -> None:
        """Выполняет откат транзакции."""
        await self.session.rollback()
