"""
Модель данных фрилансеров.
Содержит модель для хранения информации о фрилансерах.
"""

from typing import TYPE_CHECKING, List, Optional

from sqlmodel import Field, Relationship

from source.core.db import BaseModel
from source.core.mixins import TimestampMixin

if TYPE_CHECKING:
    from source.a1_models.chat import Chat
    from source.a1_models.order import Order
    from source.a1_models.user import (
        Category,
        Portfolio,
        Response,
        Review,
        Subcategory,
    )
    from source.users.models import User


class Freelancer(BaseModel, TimestampMixin, table=True):
    """Модель фрилансера."""

    __tablename__ = "freelancers"

    user_id: int = Field(foreign_key="users.id", ondelete="CASCADE")
    rating: float = Field(default=0.0)
    hourly_rate: Optional[float] = Field(default=None)
    experience_years: Optional[int] = Field(default=None)
    skills: Optional[str] = None

    category_id: Optional[int] = Field(
        default=None,
        foreign_key="categories.id",
        ondelete="SET NULL",
    )
    subcategory_id: Optional[int] = Field(
        default=None,
        foreign_key="subcategories.id",
        ondelete="SET NULL",
    )

    # Отношения
    user: Optional["User"] = Relationship(back_populates="freelancer")
    orders: List["Order"] = Relationship(back_populates="freelancer")
    chats: List["Chat"] = Relationship(back_populates="freelancer")
    portfolio: Optional["Portfolio"] = Relationship(back_populates="freelancer", cascade_delete=True)
    categories: Optional["Category"] = Relationship(back_populates="freelancer")
    subcategories: Optional["Subcategory"] = Relationship(back_populates="freelancer")
    responses: List["Response"] = Relationship(back_populates="freelancer")
    reviews: List["Review"] = Relationship(back_populates="freelancer")
