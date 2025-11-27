from typing import Any, Optional, Protocol, Sequence, TypeVar

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from .db import BaseModel

T = TypeVar("T", bound=BaseModel)


class IRepository[T](Protocol):
    session = AsyncSession

    async def find_by_filters(
        self,
        filters: dict[str, Any],
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        load_relationships: Optional[Sequence[str]] = None,
    ) -> list[T]: ...

    async def add_one(self, instance: T) -> T: ...

    async def add_many(self, instances: list[T]) -> list[T]: ...

    async def edit_one(self, pk: int, update_data: dict) -> T: ...

    async def delete_one(self, pk: int) -> None: ...


class SQLAlchemyRepository[T]:
    model: type[T]

    def __init__(self, session: AsyncSession):
        self.session = session

    async def find_by_filters(
        self,
        filters: dict[str, Any],
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        load_relationships: Optional[Sequence[str]] = None,
    ) -> list[T]:
        stmt = select(self.model)

        for key, value in filters.items():
            column = getattr(self.model, key, None)
            if column is not None:
                stmt = stmt.where(column == value)

        if load_relationships:
            for relationship_name in load_relationships:
                if hasattr(self.model, relationship_name):
                    stmt = stmt.options(selectinload(getattr(self.model, relationship_name)))
        if offset is not None:
            stmt = stmt.offset(offset)
        if limit is not None:
            stmt = stmt.limit(limit)

        res = await self.session.execute(stmt)
        return list(res.scalars().all())

    async def add_one(self, instance: T) -> T:
        self.session.add(instance)
        await self.session.flush()
        await self.session.refresh(instance)
        return instance

    async def add_many(self, instances: list[T]) -> list[T]:
        self.session.add_all(instances)
        await self.session.flush()
        for instance in instances:
            await self.session.refresh(instance)
        return instances

    async def edit_one(self, pk: int, update_data: dict) -> T:
        try:
            obj = await self.session.get(self.model, pk)

            if obj is None:
                raise Exception("Not found")

            for key, value in update_data.items():
                setattr(obj, key, value)

            await self.session.flush()
            return obj
        except Exception as e:
            raise e

    async def delete_one(self, pk: int) -> None:
        try:
            obj = await self.session.get(self.model, pk)

            if obj is None:
                return None

            await self.session.delete(obj)
            await self.session.flush()
        except Exception as e:
            raise e
