from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.task import TaskStatusEnum
from app.models.user import User
from app.schemas.task import TaskAssign, TaskCreate, TaskResponse, TaskStatusUpdate
from app.services.task_service import TaskService

router = APIRouter()


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(
    payload: TaskCreate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    return TaskService(db).create_task(payload)


@router.patch("/{task_id}/assign", response_model=TaskResponse)
def assign_task(
    task_id: int,
    payload: TaskAssign,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    return TaskService(db).assign_task(task_id, payload)


@router.patch("/{task_id}/status", response_model=TaskResponse)
def update_status(
    task_id: int,
    payload: TaskStatusUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    return TaskService(db).update_status(task_id, payload)


@router.get("", response_model=dict)
def list_tasks(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    project_id: int | None = Query(default=None),
    status: TaskStatusEnum | None = Query(default=None),
    assigned_to: int | None = Query(default=None),
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    tasks, total = TaskService(db).list_tasks(
        page=page,
        size=size,
        project_id=project_id,
        status=status,
        assigned_to=assigned_to,
    )
    return {
        "page": page,
        "size": size,
        "total": total,
        "items": [TaskResponse.model_validate(task).model_dump() for task in tasks],
    }

