from datetime import date

from pydantic import BaseModel, Field

from app.models.task import TaskStatusEnum


class TaskCreate(BaseModel):
    title: str = Field(min_length=2, max_length=150)
    description: str | None = Field(default=None, max_length=2000)
    project_id: int
    assigned_to: int | None = None
    due_date: date | None = None


class TaskAssign(BaseModel):
    assigned_to: int


class TaskStatusUpdate(BaseModel):
    status: TaskStatusEnum


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    status: TaskStatusEnum
    project_id: int
    assigned_to: int | None
    due_date: date | None

    class Config:
        from_attributes = True

