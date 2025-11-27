from datetime import datetime

from sqlalchemy import func
from sqlmodel import Field


class CreatedAtMixin:
    """Миксин с полем модели created_at для метки времени создания."""

    created_at: datetime = Field(
        sa_column_kwargs={
            "server_default": func.now(),
        },
    )


class UpdatedAtMixin:
    """Миксин с полем модели updated_at для метки последнего обновления."""

    updated_at: datetime = Field(
        sa_column_kwargs={
            "server_default": func.now(),
        },
    )


class TimestampMixin(CreatedAtMixin, UpdatedAtMixin):
    """Миксин с полями временных меток создания и последнего обновления."""

    pass
