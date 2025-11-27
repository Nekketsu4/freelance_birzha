from typing import Callable, Type, TypeVar

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from source.core.base_service import IService
from source.core.base_uow import IUOW, GenericUOW
from source.core.db import DbSession

T = TypeVar("T", bound=IService)


def get_uow(
    repositories: dict,
) -> Callable[[AsyncSession], IUOW]:
    """
    Создает фабрику для генерации экземпляров Unit of Work (UoW).

    Parameters:
        repositories (dict): Словарь репозиториев, которые будут интегрированы
            в Unit of Work.

    Returns:
        Callable[[AsyncSession], IUOW]: Фабрика для создания экземпляров
            `IUOW`.
    """

    def uow_factory(
        session: AsyncSession = DbSession,
    ) -> IUOW:
        """
        Внутренняя фабрика для создания экземпляров GenericUOW.

        Parameters:
            session (AsyncSession): Асинхронная сессия базы данных.

        Returns:
            IUOW: Экземпляр `GenericUOW`, сконфигурированный с предоставленными
                репозиториями.
        """
        return GenericUOW(session, repositories)

    return uow_factory


def get_service(
    service_class: Type[T],
    uow_factory: Callable[[AsyncSession], IUOW],
) -> Callable:
    """
    Создает фабрику для генерации экземпляров сервиса.

    Parameters:
        service_class (Type[T]): Класс сервиса, который будет
            создан.
        uow_factory (Callable[[AsyncSession], IUOW]): Фабрика для создания
            экземпляров Unit of Work.

    Returns:
        Callable[[AsyncSession], T]: Фабрика для создания
            экземпляров указанного сервиса.
    """

    def service_factory(
        uow: IUOW = Depends(uow_factory),
    ) -> T:
        """
        Внутренняя фабрика для создания экземпляров сервиса.

        Parameters:
            uow (IUOW): Экземпляр Unit of Work.

        Returns:
            UsersService: Экземпляр указанного сервиса, сконфигурированный с
            предоставленным UoW.
        """
        return service_class(uow)

    return service_factory
