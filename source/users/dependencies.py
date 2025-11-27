from typing import Annotated

from fastapi import Depends

from source.core.base_dependencies import get_service, get_uow
from source.customers.repositories import SQLAlchemyCustomersRepository
from source.freelancers.repositories import SQLAlchemyFreelancersRepository

from .repositories import SQLAlchemyUsersRepository
from .services import UsersService

users_uow_factory = get_uow(
    {
        "users": SQLAlchemyUsersRepository,
    }
)
users_freelancers_customers_uow_factory = get_uow(
    {
        "users": SQLAlchemyUsersRepository,
        "freelancers": SQLAlchemyFreelancersRepository,
        "customers": SQLAlchemyCustomersRepository,
    }
)

UsersOnlyService = Annotated[UsersService, Depends(get_service(UsersService, users_uow_factory))]
UsersFreelancersCustomersService = Annotated[
    UsersService,
    Depends(get_service(UsersService, users_freelancers_customers_uow_factory)),
]
