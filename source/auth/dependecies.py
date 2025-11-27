from typing import Annotated

from fastapi import Depends

from source.core.base_dependencies import get_service, get_uow

from .repositories import SQLAlchemyAuthUserRepository
from .services import AuthUserService
from ..customers.repositories import SQLAlchemyCustomersRepository
from ..freelancers.repositories import SQLAlchemyFreelancersRepository

auth_user_uow_factory = get_uow(
    {
        "auth_users": SQLAlchemyAuthUserRepository,
        "freelancers": SQLAlchemyFreelancersRepository,
        "customers": SQLAlchemyCustomersRepository,
    }
)

AuthOnlyService = Annotated[
    AuthUserService,
    Depends(get_service(AuthUserService, auth_user_uow_factory)),
]
