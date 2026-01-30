import uuid
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.db.session import get_db
from app.features.users.schemas import UserCreate, UserListResponse, UserRead, UserUpdate
from app.features.users.service import create_user, delete_user, get_user, list_users, update_user

router = APIRouter(prefix="/users")


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user_endpoint(payload: UserCreate, db: Session = Depends(get_db)) -> UserRead:
    user = create_user(db, payload)
    return user


@router.get("/{user_id}", response_model=UserRead)
def get_user_endpoint(user_id: uuid.UUID, db: Session = Depends(get_db)) -> UserRead:
    user = get_user(db, user_id)
    if not user:
        raise NotFoundError("user not found")
    return user


@router.get("", response_model=UserListResponse)
def list_users_endpoint(
    limit: int = 20, offset: int = 0, db: Session = Depends(get_db)
) -> UserListResponse:
    if limit < 1:
        limit = 1
    if offset < 0:
        offset = 0
    items, total = list_users(db, limit=limit, offset=offset)
    page = (offset // limit) + 1
    total_pages = (total + limit - 1) // limit if total else 0
    return UserListResponse(
        items=items,
        total=total,
        limit=limit,
        offset=offset,
        page=page,
        total_pages=total_pages,
    )


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user_endpoint(user_id: uuid.UUID, db: Session = Depends(get_db)) -> None:
    delete_user(db, user_id)


@router.put("/{user_id}", response_model=UserRead)
def update_user_endpoint(
    user_id: uuid.UUID, payload: UserUpdate, db: Session = Depends(get_db)
) -> UserRead:
    user = update_user(db, user_id, payload)
    return user
