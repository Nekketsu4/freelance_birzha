from typing import Any, Optional, Sequence

from source.core.base_service import IService

from .models import Customer
from .schemas.dtos import CustomerUpdateIn
from .uow import ICustomersUOW


class ICustomersService(IService[Customer]):
    pass


class CustomersService(ICustomersService):
    def __init__(self, uow: ICustomersUOW):
        self.uow = uow

    async def get_customers(
        self,
        filters: dict[str, Any],
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        load_relationships: Optional[Sequence[str]] = None,
    ) -> list[Customer]:
        async with self.uow as uow:
            return await uow.customers.find_by_filters(
                filters,
                limit,
                offset,
                load_relationships,
            )

    async def update_customer(self, customer_id: int, data: CustomerUpdateIn) -> Customer:
        async with self.uow as uow:
            updated = await uow.customers.edit_one(customer_id, data.model_dump(exclude_unset=True))
        return updated
