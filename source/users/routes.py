from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status

from source.a3_logic.auth_logic import get_current_user
from source.users.schemas.dtos import (
    UserCreateIn,
    UserCreateOut,
    UserMeOut,
    UserUpdateIn,
)
from source.users.schemas.filters import UsersFilters

from .dependencies import UsersFreelancersCustomersService, UsersOnlyService
from .models import User

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", response_model=UserMeOut)
async def get_me(user_data: User = Depends(get_current_user)):
    return user_data


@router.get("/", response_model=list[UserMeOut])
async def get_user(
    users_service: UsersOnlyService,
    params: Annotated[UsersFilters, Query()],
):
    filters = params.model_dump(exclude_none=True)
    limit = filters.pop("limit", None)
    offset = filters.pop("offset", None)
    user = await users_service.get_user(
        filters,
        limit,
        offset,
        ["notifications"],
    )
    return user


@router.post("/", response_model=UserCreateOut)
async def create_user(
    user_data: UserCreateIn,
    users_service: UsersFreelancersCustomersService,
):
    try:
        return await users_service.create_user(user_data)
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=repr(exc),
        )


@router.put("/me", response_model=UserUpdateIn)
async def update_user(
    user_data: UserUpdateIn,
    users_service: UsersOnlyService,
    current_user: User = Depends(get_current_user),
):
    try:
        user = await users_service.update_user(current_user, user_data)
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=repr(exc),
        )
    return user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int,
    users_service: UsersFreelancersCustomersService,
    current_user: User = Depends(get_current_user),
) -> None:
    await users_service.delete_user(user_id)
