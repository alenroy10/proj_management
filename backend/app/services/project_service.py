from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.project import Project
from app.repositories.project_repository import ProjectRepository
from app.schemas.project import ProjectCreate, ProjectUpdate


class ProjectService:
    def __init__(self, db: Session):
        self.db = db
        self.project_repo = ProjectRepository(db)

    def create_project(self, payload: ProjectCreate, created_by: int) -> Project:
        project = Project(name=payload.name, description=payload.description, created_by=created_by)
        try:
            self.project_repo.create(project)
            self.db.commit()
            self.db.refresh(project)
            return project
        except Exception:
            self.db.rollback()
            raise

    def list_projects(self, page: int, size: int) -> tuple[list[Project], int]:
        offset = (page - 1) * size
        return self.project_repo.list(offset=offset, limit=size)

    def update_project(self, project_id: int, payload: ProjectUpdate) -> Project:
        project = self.project_repo.get_by_id(project_id)
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")

        if payload.name is not None:
            project.name = payload.name
        if payload.description is not None:
            project.description = payload.description

        try:
            self.db.commit()
            self.db.refresh(project)
            return project
        except Exception:
            self.db.rollback()
            raise

    def delete_project(self, project_id: int) -> None:
        project = self.project_repo.get_by_id(project_id)
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
        try:
            self.project_repo.delete(project)
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
