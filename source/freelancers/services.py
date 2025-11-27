from typing import Any, Optional, Sequence

from source.core.base_service import IService

from .models import Freelancer
from .schemas.dtos import FreelancerUpdateIn
from .uow import IFreelancersUOW


class IFreelancersService(IService[Freelancer]):
    pass


class FreelancersService(IFreelancersService):
    def __init__(self, uow: IFreelancersUOW):
        self.uow = uow

    async def get_freelancers(
        self,
        filters: dict[str, Any],
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        load_relationships: Optional[Sequence[str]] = None,
    ) -> list[Freelancer]:
        async with self.uow as uow:
            return await uow.freelancers.find_by_filters(
                filters,
                limit,
                offset,
                load_relationships,
            )

    async def update_freelancer(self, freelancer_id: int, data: FreelancerUpdateIn) -> Freelancer:
        async with self.uow as uow:
            updated = await uow.freelancers.edit_one(freelancer_id, data.model_dump(exclude_unset=True))
        return updated
