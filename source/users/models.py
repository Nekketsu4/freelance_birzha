"""
Модель данных пользователей.
Содержит модель для хранения информации о пользователях системы.
"""

from datetime import date
from enum import Enum
from typing import TYPE_CHECKING, List, Optional

from sqlmodel import Field, Relationship

from source.core.db import BaseModel
from source.core.mixins import TimestampMixin

if TYPE_CHECKING:
    from source.a1_models.chat import Message
    from source.a1_models.user import (
        Customer,
        Freelancer,
        Notification,
        UserSubscription,
    )


class UserRole(str, Enum):
    """Класс выбора роли."""

    CUSTOMER = "customer"
    FREELANCER = "freelancer"


class User(BaseModel, TimestampMixin, table=True):
    """Пользователь."""

    __tablename__ = "users"

    email: str = Field(unique=True, index=True)
    password: str
    role: UserRole = Field(default=UserRole.FREELANCER)
    is_confirmed: bool = Field(default=False)
    is_admin: bool = Field(default=False)
    is_active: bool = Field(default=True)
    username: Optional[str] = Field(default=None, index=True, unique=True)
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    date_of_birth: Optional[date] = None
    phone_number: Optional[str] = None
    bio: Optional[str] = None
    location: Optional[str] = None
    avatar: Optional[str] = None

    # Отношения
    customer: Optional["Customer"] = Relationship(back_populates="user")
    freelancer: Optional["Freelancer"] = Relationship(back_populates="user")
    messages: List["Message"] = Relationship(back_populates="sender")
    notifications: Optional["Notification"] = Relationship(
        back_populates="user",
        cascade_delete=True,
    )
    subscriptions: List["UserSubscription"] = Relationship(back_populates="user")
