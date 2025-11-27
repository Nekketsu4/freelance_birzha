from typing import Annotated

from fastapi import Depends

from source.core.base_dependencies import get_service, get_uow

from .repositories import SQLAlchemyFreelancersRepository
from .services import FreelancersService

freelancers_uow_factory = get_uow(
    {
        "freelancers": SQLAlchemyFreelancersRepository,
    }
)

FreelancersOnlyService = Annotated[
    FreelancersService,
    Depends(get_service(FreelancersService, freelancers_uow_factory)),
]
