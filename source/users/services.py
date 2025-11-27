from typing import Any, Optional, Sequence, Dict

from source.a3_logic.auth_logic import get_password_hash
from source.core.base_service import IService
from source.customers.models import Customer
from source.freelancers.models import Freelancer
from source.users.models import User
from source.users.schemas.dtos import UserCreateIn, UserUpdateIn

from .uow import IUsersUOW


class IUsersService(IService[User]):
    pass


class UsersService(IUsersService):
    def __init__(self, uow: IUsersUOW):
        self.uow = uow

    async def get_user(
        self,
        filters: dict[str, Any],
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        load_relationships: Optional[Sequence[str]] = None,
    ) -> list[User]:
        async with self.uow as user_uow:
            user = await user_uow.users.find_by_filters(
                filters,
                limit,
                offset,
                load_relationships,
            )
            return user

    async def create_user(self, user_data: UserCreateIn) -> User:
        try:
            new_user_data = user_data.model_dump()
            raw_password = new_user_data.pop("password")
            new_user = User(
                **new_user_data,
                password=self._hash_password(raw_password),
            )
        except Exception as exc:
            raise ValueError(repr(exc))
        async with self.uow as users_uow:
            user = await users_uow.users.add_one(instance=new_user)
            await users_uow.freelancers.add_one(Freelancer(user_id=user.get_id))
            await users_uow.customers.add_one(Customer(user_id=user.get_id))
        return user

    async def update_user(self, current_user: User, user_data: UserUpdateIn) -> User:
        async with self.uow as users_uow:
            user = await users_uow.users.edit_one(
                current_user.get_id,
                user_data.model_dump(exclude_unset=True),
            )
        return user

    def _hash_password(self, password: str) -> str:
        return get_password_hash(password)

    async def delete_user(self, user_id: int) -> None:
        async with self.uow as users_uow:
            user = await users_uow.users.find_by_filters(
                {"id": user_id},
                load_relationships=[
                    "freelancer",
                    "customer",
                ],
            )
            if user:
                await users_uow.freelancers.delete_one(pk=user[0].freelancer.get_id)
                await users_uow.customers.delete_one(pk=user[0].customer.get_id)
                await users_uow.users.delete_one(pk=user[0].get_id)
