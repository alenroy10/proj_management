from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import require_admin
from app.schemas.user import UserCreate, UserResponse
from app.services.user_service import UserService

router = APIRouter()


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(
    payload: UserCreate,
    db: Session = Depends(get_db),
    _: object = Depends(require_admin),
):
    return UserService(db).create_user(payload)


@router.get("", response_model=dict)
def list_users(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
    _: object = Depends(require_admin),
):
    users, total = UserService(db).list_users(page=page, size=size)
    return {
        "page": page,
        "size": size,
        "total": total,
        "items": [UserResponse.model_validate(user).model_dump() for user in users],
    }

