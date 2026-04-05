from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, user: User) -> User:
        self.db.add(user)
        return user

    def get_by_email(self, email: str) -> User | None:
        stmt = select(User).where(User.email == email)
        return self.db.execute(stmt).scalar_one_or_none()

    def get_by_id(self, user_id: int) -> User | None:
        return self.db.get(User, user_id)

    def list(self, offset: int, limit: int) -> tuple[list[User], int]:
        stmt = select(User).offset(offset).limit(limit)
        users = self.db.execute(stmt).scalars().all()
        total = self.db.query(User).count()
        return users, total

