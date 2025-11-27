from typing import Optional

from pydantic import BaseModel, Field


class CustomerFilters(BaseModel):
    raiting: Optional[float] = Field(None, description="Фильтр по рейтингу")
    limit: int = Field(20, ge=1, le=500, description="Лимит возвращаемых записей.")
    offset: int = Field(0, ge=0, description="Сколько записей пропустить.")
