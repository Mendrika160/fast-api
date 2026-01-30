from datetime import datetime
import uuid

from pydantic import BaseModel, Field


class AccountCreate(BaseModel):
    user_id: uuid.UUID = Field(...)


class AccountRead(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime

    class Config:
        from_attributes = True
