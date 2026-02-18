from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime, date
from enum import Enum


class TodoType(str, Enum):
    Daily = "Daily"
    Time_Limited = "Time_Limited"
    Unlimited = "Unlimited"


class TodoCreate(BaseModel):
    title: str = Field(..., min_length=1)
    description: str | None = None
    type: TodoType
    expires_at: datetime | None = None


class TodoResponse(BaseModel):
    id: int
    type: TodoType
    title: str
    description: str | None
    expires_at: datetime | None
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class UpdateTodoRequest(BaseModel):
    title: str | None = None
    description: str | None = None
    type: TodoType | None = None
    expires_at: datetime | None = None

class TodoActivityResponse(BaseModel):
    activity_date: date
    is_completed: bool


class PaginationResponse(BaseModel):
    items: list[TodoResponse]
    total: int
    skip: int
    limit: int