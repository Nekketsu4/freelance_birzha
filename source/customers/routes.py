from typing import Annotated

from fastapi import APIRouter, HTTPException, Query, status

from .dependencies import CustomersOnlyService
from .schemas.dtos import CustomerOut, CustomerUpdateIn
from .schemas.filters import CustomerFilters

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.get("/", response_model=list[CustomerOut])
async def list_customers(
    service: CustomersOnlyService,
    params: Annotated[CustomerFilters, Query()],
):
    filters = params.model_dump(exclude_unset=True)
    limit = filters.pop("limit", None)
    offset = filters.pop("offset", None)
    return await service.get_customers(
        filters,
        limit,
        offset,
        ["users"],
    )


@router.get("/{customer_id}", response_model=CustomerOut)
async def get_customer(
    customer_id: int,
    service: CustomersOnlyService,
):
    items = await service.get_customers({"id": customer_id})
    if not items:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Заказчик не найден")
    return items[0]


@router.put("/{customer_id}", response_model=CustomerOut)
async def update_customer(customer_id: int, data: CustomerUpdateIn, service: CustomersOnlyService):
    try:
        return await service.update_customer(customer_id, data)
    except Exception as exc:
        message = str(exc)
        if "Not found" in message:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Заказчик не найден",
            )
        raise HTTPException(status_code=400, detail=message)
