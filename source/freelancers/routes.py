from typing import Annotated

from fastapi import APIRouter, HTTPException, Query, status

from .dependencies import FreelancersOnlyService
from .schemas.dtos import FreelancerOut, FreelancerUpdateIn
from .schemas.filters import FreelancersFilters

router = APIRouter(prefix="/freelancers", tags=["Freelancers"])


@router.get("/", response_model=list[FreelancerOut])
async def list_freelancers(
    service: FreelancersOnlyService,
    params: Annotated[FreelancersFilters, Query()],
):
    filters = params.model_dump(exclude_none=True)
    limit = filters.pop("limit", None)
    offset = filters.pop("ofset", None)
    return await service.get_freelancers(filters, limit, offset)


@router.get("/{freelancer_id}", response_model=FreelancerOut)
async def get_freelancer(
    freelancer_id: int,
    service: FreelancersOnlyService,
):
    items = await service.get_freelancers({"id": freelancer_id})
    if not items:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Фрилансер не найден")
    return items[0]


@router.put("/{freelancer_id}", response_model=FreelancerOut)
async def update_freelancer(
    freelancer_id: int,
    data: FreelancerUpdateIn,
    service: FreelancersOnlyService,
):
    try:
        return await service.update_freelancer(freelancer_id, data)
    except Exception as exc:
        message = str(exc)
        if "Not found" in message:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Фрилансер не найден",
            )
        raise HTTPException(status_code=400, detail=message)
