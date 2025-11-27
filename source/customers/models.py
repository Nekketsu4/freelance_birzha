"""
Модель данных заказчиков.
Содержит модель для хранения информации о заказчиках.
"""

from typing import TYPE_CHECKING, List, Optional

from sqlmodel import Field, Relationship

from source.core.db import BaseModel
from source.core.mixins import TimestampMixin

if TYPE_CHECKING:
    from source.a1_models.chat import Chat
    from source.a1_models.order import Order
    from source.a1_models.user import Review
    from source.users.models import User


class Customer(BaseModel, TimestampMixin, table=True):
    """Модель заказчика."""

    __tablename__ = "customers"

    user_id: int = Field(foreign_key="users.id", ondelete="CASCADE")
    rating: float = Field(default=0.0)

    # Отношения
    user: Optional["User"] = Relationship(back_populates="customer")
    orders: List["Order"] = Relationship(back_populates="customer")
    chats: List["Chat"] = Relationship(back_populates="customer")
    reviews: List["Review"] = Relationship(back_populates="customer")
