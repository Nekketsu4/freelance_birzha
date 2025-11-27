from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class UsersFilters(BaseModel):
    first_name: Optional[str] = Field(None, description="Фильтр по фамилии")
    last_name: Optional[str] = Field(None, description="Фильтр по фамилии")
    email: Optional[EmailStr] = Field(None, description="Фильтр по email")
    phone_number: Optional[str] = Field(None, description="Фильтр по телефонному номеру")
    limit: int = Field(20, ge=1, le=500, description="Лимит возвращаемых записей.")
    offset: int = Field(0, ge=0, description="Сколько записей пропустить.")
