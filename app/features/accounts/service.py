import uuid

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, NotFoundError
from app.features.accounts.models import Account
from app.features.accounts.schemas import AccountCreate
from app.features.users.models import User


def create_account(db: Session, payload: AccountCreate) -> Account:
    user = db.query(User).filter(User.id == payload.user_id).first()
    if not user:
        raise NotFoundError("user not found")

    account = Account(user_id=payload.user_id)
    db.add(account)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ConflictError("account already exists for user")
    db.refresh(account)
    return account


def get_account(db: Session, account_id: uuid.UUID) -> Account | None:
    return db.query(Account).filter(Account.id == account_id).first()
