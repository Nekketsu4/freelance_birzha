from typing import Any, Optional, Protocol, Sequence, TypeVar

from pydantic import BaseModel

from source.core.base_uow import IUOW

T = TypeVar("T", bound=BaseModel)


class IService[T](Protocol):
    def __init__(self, uow: IUOW) -> None: ...

    pass
