from sqlalchemy.exc import IntegrityError

from app.core.database import SessionLocal
from app.core.security import hash_password
from app.models.user import RoleEnum, User


def seed_admin() -> None:
    db = SessionLocal()
    try:
        existing = db.query(User).filter(User.email == "admin@example.com").first()
        if existing:
            print("Admin user already exists: admin@example.com")
            return

        admin = User(
            name="Admin User",
            email="admin@example.com",
            hashed_password=hash_password("admin123"),
            role=RoleEnum.admin,
        )
        db.add(admin)
        db.commit()
        print("Seeded admin user: admin@example.com / admin123")
    except IntegrityError:
        db.rollback()
        print("Admin user already exists")
    finally:
        db.close()


if __name__ == "__main__":
    seed_admin()

