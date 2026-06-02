from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field


class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_length=500)


class TodoUpdate(BaseModel):
    completed: bool


class TodoResponse(BaseModel):
    id: UUID
    title: str
    completed: bool
    created_at: datetime

    model_config = {"from_attributes": True}
