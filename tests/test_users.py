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


def test_auth_required(client):
    resp = client.get("/api/users")
    assert resp.status_code == 401


def test_list_users_ok(client, monkeypatch):
    now = datetime.now(timezone.utc)
    user = SimpleNamespace(
        id=uuid.uuid4(),
        name="Alice",
        email="alice@example.com",
        created_at=now,
    )

    def fake_list_users(db, limit=100, offset=0):
        return [user], 1

    monkeypatch.setattr("app.features.users.routes.list_users", fake_list_users)

    resp = client.get("/api/users?limit=10&offset=0", headers=_auth_headers())
    assert resp.status_code == 200
    data = resp.json()
    assert data["total"] == 1
    assert data["limit"] == 10
    assert data["offset"] == 0
    assert data["page"] == 1
    assert data["total_pages"] == 1
    assert data["items"][0]["email"] == "alice@example.com"


def test_create_user_ok(client, monkeypatch):
    now = datetime.now(timezone.utc)
    user = SimpleNamespace(
        id=uuid.uuid4(),
        name="Bob",
        email="bob@example.com",
        created_at=now,
    )

    def fake_create_user(db, payload):
        return user

    monkeypatch.setattr("app.features.users.routes.create_user", fake_create_user)

    resp = client.post(
        "/api/users",
        json={"name": "Bob", "email": "bob@example.com"},
        headers=_auth_headers(),
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["name"] == "Bob"
    assert data["email"] == "bob@example.com"
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data


def test_get_user_not_found(client, monkeypatch):
    def fake_get_user(db, user_id):
        return None

    monkeypatch.setattr("app.features.users.routes.get_user", fake_get_user)

    resp = client.get(f"/api/users/{uuid.uuid4()}", headers=_auth_headers())
    assert resp.status_code == 404
    assert resp.json()["error"]["code"] == "not_found"
