from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.project import Project
from app.models.task import Task, TaskStatusEnum
from app.models.user import User
from app.repositories.task_repository import TaskRepository
from app.schemas.task import TaskAssign, TaskCreate, TaskStatusUpdate


class TaskService:
    def __init__(self, db: Session):
        self.db = db
        self.task_repo = TaskRepository(db)

    def create_task(self, payload: TaskCreate) -> Task:
        project = self.db.get(Project, payload.project_id)
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")

        if payload.assigned_to is not None and not self.db.get(User, payload.assigned_to):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Assigned user not found")

        task = Task(
            title=payload.title,
            description=payload.description,
            project_id=payload.project_id,
            assigned_to=payload.assigned_to,
            due_date=payload.due_date,
        )
        try:
            self.task_repo.create(task)
            self.db.commit()
            self.db.refresh(task)
            return task
        except Exception:
            self.db.rollback()
            raise

    def assign_task(self, task_id: int, payload: TaskAssign) -> Task:
        task = self.task_repo.get_by_id(task_id)
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
        if not self.db.get(User, payload.assigned_to):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

        try:
            task.assigned_to = payload.assigned_to
            self.db.commit()
            self.db.refresh(task)
            return task
        except Exception:
            self.db.rollback()
            raise

    def update_status(self, task_id: int, payload: TaskStatusUpdate) -> Task:
        task = self.task_repo.get_by_id(task_id)
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
        try:
            task.status = payload.status
            self.db.commit()
            self.db.refresh(task)
            return task
        except Exception:
            self.db.rollback()
            raise

    def list_tasks(
        self,
        page: int,
        size: int,
        project_id: int | None = None,
        status: TaskStatusEnum | None = None,
        assigned_to: int | None = None,
    ) -> tuple[list[Task], int]:
        offset = (page - 1) * size
        return self.task_repo.list(
            offset=offset,
            limit=size,
            project_id=project_id,
            status=status,
            assigned_to=assigned_to,
        )
