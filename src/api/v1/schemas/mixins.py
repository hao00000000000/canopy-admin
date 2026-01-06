from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field


class IdMixin(BaseModel):
    id: UUID

class TimestampMixin(BaseModel):
    created_at: datetime
    updated_at: datetime

class PaginationMixin(BaseModel):
    limit: int = Field(default=0)
    offset: int = Field(default=0)
    total: int
