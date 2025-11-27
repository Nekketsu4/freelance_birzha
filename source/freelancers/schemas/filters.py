from typing import Optional

from pydantic import BaseModel, Field


class FreelancersFilters(BaseModel):
    rating: Optional[float] = Field(None, description="Фильтр по рейтингу")
    hourly_rate: Optional[float] = Field(None, description="Фильтр по часовой ставке")
    experience_years: Optional[int] = Field(None, description="Фильтр по годам опыта")
    skills: Optional[str] = Field(None, description="Фильтр по навыкам")
    limit: int = Field(20, ge=1, le=500, description="Лимит возвращаемых записей.")
    offset: int = Field(0, ge=0, description="Сколько записей пропустить.")
