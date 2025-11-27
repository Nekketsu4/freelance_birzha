from typing import Annotated

from fastapi import Depends

from source.core.base_dependencies import get_service, get_uow
from source.customers.repositories import SQLAlchemyCustomersRepository

from .repositories import SQLAlchemyCustomersRepository
from .services import CustomersService

customers_uow_factory = get_uow(
    {
        "customers": SQLAlchemyCustomersRepository,
    }
)

CustomersOnlyService = Annotated[
    CustomersService,
    Depends(get_service(CustomersService, customers_uow_factory)),
]
