from datetime import date
from typing import Optional

from pydantic import BaseModel, EmailStr, Field

from source.users.models import UserRole


class BaseUser(BaseModel):
    email: str
    role: UserRole


class UserCreateIn(BaseUser):
    email: EmailStr
    password: str
    password_confirm: str
    role: UserRole = Field(default=UserRole.FREELANCER)


class UserCreateOut(BaseUser):
    id: int


class UserUpdateIn(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role: Optional[UserRole] = None
    username: Optional[str] = None
    date_of_birth: Optional[date] = None
    phone_number: Optional[str] = None
    bio: Optional[str] = None
    location: Optional[str] = None
    avatar: Optional[str] = None


class NotificationForUserOut(BaseModel):
    on_email: bool = Field(alias="email_notifications")
    on_push: bool = Field(alias="push_notifications")
    on_sms: bool = Field(alias="sms_notifications")


class UserMeOut(BaseModel):
    id: int
    first_name: Optional[str] = None
    last_name: Optional[str]
    email: EmailStr
    phone_number: Optional[str] = None
    notifications: Optional[NotificationForUserOut]
