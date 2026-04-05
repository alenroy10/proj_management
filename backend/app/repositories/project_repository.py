from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.project import Project


class ProjectRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, project: Project) -> Project:
        self.db.add(project)
        return project

    def get_by_id(self, project_id: int) -> Project | None:
        return self.db.get(Project, project_id)

    def list(self, offset: int, limit: int) -> tuple[list[Project], int]:
        stmt = select(Project).offset(offset).limit(limit)
        projects = self.db.execute(stmt).scalars().all()
        total = self.db.query(Project).count()
        return projects, total

    def delete(self, project: Project) -> None:
        self.db.delete(project)

