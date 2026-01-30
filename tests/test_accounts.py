import os
import uuid
from datetime import datetime, timezone
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient


os.environ.setdefault("DATABASE_URL", "sqlite:///:memory:")
os.environ.setdefault("API_KEY", "test-key")

from app.main import app  # noqa: E402


@pytest.fixture()
def client():
    return TestClient(app)


def _auth_headers():
    return {"X-API-Key": os.environ["API_KEY"]}


def test_create_account_ok(client, monkeypatch):
    now = datetime.now(timezone.utc)
    account = SimpleNamespace(
        id=uuid.uuid4(),
        user_id=uuid.uuid4(),
        created_at=now,
    )

    def fake_create_account(db, payload):
        return account

    monkeypatch.setattr("app.features.accounts.routes.create_account", fake_create_account)

    resp = client.post(
        "/api/accounts",
        json={"user_id": str(account.user_id)},
        headers=_auth_headers(),
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["user_id"] == str(account.user_id)
