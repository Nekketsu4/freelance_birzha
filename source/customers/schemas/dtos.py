from pydantic import BaseModel, Field


class BaseCustomer(BaseModel):
    rating: float = Field(default=0.0)


class CustomerOut(BaseCustomer):
    id: int


class CustomerUpdateIn(BaseCustomer):
    pass
