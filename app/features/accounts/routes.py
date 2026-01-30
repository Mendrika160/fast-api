import uuid

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.db.session import get_db
from app.features.accounts.schemas import AccountCreate, AccountRead
from app.features.accounts.service import create_account, get_account

router = APIRouter(prefix="/accounts")


@router.post("", response_model=AccountRead, status_code=status.HTTP_201_CREATED)
def create_account_endpoint(
    payload: AccountCreate, db: Session = Depends(get_db)
) -> AccountRead:
    account = create_account(db, payload)
    return account


@router.get("/{account_id}", response_model=AccountRead)
def get_account_endpoint(
    account_id: uuid.UUID, db: Session = Depends(get_db)
) -> AccountRead:
    account = get_account(db, account_id)
    if not account:
        raise NotFoundError("account not found")
    return account
