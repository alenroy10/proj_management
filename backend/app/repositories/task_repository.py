from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.task import Task, TaskStatusEnum


class TaskRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, task: Task) -> Task:
        self.db.add(task)
        return task

    def get_by_id(self, task_id: int) -> Task | None:
        return self.db.get(Task, task_id)

    def list(
        self,
        offset: int,
        limit: int,
        project_id: int | None = None,
        status: TaskStatusEnum | None = None,
        assigned_to: int | None = None,
    ) -> tuple[list[Task], int]:
        stmt = select(Task)
        count_query = self.db.query(Task)

        if project_id is not None:
            stmt = stmt.where(Task.project_id == project_id)
            count_query = count_query.filter(Task.project_id == project_id)
        if status is not None:
            stmt = stmt.where(Task.status == status)
            count_query = count_query.filter(Task.status == status)
        if assigned_to is not None:
            stmt = stmt.where(Task.assigned_to == assigned_to)
            count_query = count_query.filter(Task.assigned_to == assigned_to)

        tasks = self.db.execute(stmt.offset(offset).limit(limit)).scalars().all()
        total = count_query.count()
        return tasks, total

