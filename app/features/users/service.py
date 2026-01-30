import uuid
from sqlalchemy.exc import IntegrityError
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, NotFoundError
from app.features.users.models import User
from app.features.users.schemas import UserCreate, UserUpdate


def create_user(db: Session, payload: UserCreate) -> User:
    user = User(name=payload.name, email=payload.email)
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ConflictError("email already exists")
    db.refresh(user)
    return user


def get_user(db: Session, user_id: uuid.UUID) -> User | None:
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_email(db: Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email).first()


def list_users(db: Session, limit: int = 100, offset: int = 0) -> tuple[list[User], int]:
    items = db.query(User).order_by(User.id).offset(offset).limit(limit).all()
    total = db.query(func.count(User.id)).scalar() or 0
    return items, int(total)


def delete_user(db: Session, user_id: uuid.UUID) -> bool:
    user = get_user(db, user_id)
    if not user:
        raise NotFoundError("user not found")
    db.delete(user)
    db.commit()
    return True


def update_user(db: Session, user_id: uuid.UUID, payload: UserUpdate) -> User:
    user = get_user(db, user_id)
    if not user:
        raise NotFoundError("user not found")
    if payload.name is not None:
        user.name = payload.name
    if payload.email is not None:
        user.email = payload.email
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ConflictError("email already exists")
    db.refresh(user)
    return user
