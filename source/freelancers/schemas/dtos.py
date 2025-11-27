from typing import Optional

from pydantic import BaseModel, Field


class FreelancerBase(BaseModel):
    rating: float = Field(default=0.0)
    hourly_rate: Optional[float] = None
    experience_years: Optional[int] = None
    skills: Optional[str] = None


class FreelancerUpdateIn(BaseModel):
    rating: Optional[float] = None
    hourly_rate: Optional[float] = None
    experience_years: Optional[int] = None
    skills: Optional[str] = None


class FreelancerOut(FreelancerBase):
    id: int
    user_id: int

    model_config = {
        "from_attributes": True,
    }
