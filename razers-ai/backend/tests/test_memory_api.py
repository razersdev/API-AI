
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

import main

from database.connection import Base
from database.models import Memory


@pytest.fixture
def api_client(monkeypatch):
    """Provide API client with isolated in-memory database."""

    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine,
    )

    Base.metadata.create_all(bind=engine)

    monkeypatch.setattr(
        main,
        "SessionLocal",
        TestingSessionLocal,
    )

    with TestClient(main.app) as client:
        yield client

    Base.metadata.drop_all(bind=engine)
    engine.dispose()


def test_create_memory_api(api_client):
    response = api_client.post(
        "/memories",
        json={
            "content": "Learning FastAPI",
            "category": "Programming",
            "importance": 3,
            "source_conversation_id": "conversation-001",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["content"] == "Learning FastAPI"
    assert data["category"] == "programming"
    assert data["importance"] == 3
    assert data["source_conversation_id"] == "conversation-001"
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data


def test_get_all_memories_api(api_client):
    api_client.post(
        "/memories",
        json={
            "content": "Memory One",
            "category": "general",
        },
    )

    api_client.post(
        "/memories",
        json={
            "content": "Memory Two",
            "category": "general",
        },
    )

    response = api_client.get("/memories")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_memory_by_id_api(api_client):
    created = api_client.post(
        "/memories",
        json={
            "content": "Test Memory",
            "category": "testing",
        },
    )

    memory_id = created.json()["id"]

    response = api_client.get(f"/memories/{memory_id}")

    assert response.status_code == 200
    assert response.json()["content"] == "Test Memory"


def test_get_nonexistent_memory_api(api_client):
    response = api_client.get("/memories/9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Memory not found"


def test_update_memory_api(api_client):
    created = api_client.post(
        "/memories",
        json={
            "content": "Old Content",
            "category": "general",
            "importance": 1,
        },
    )

    memory_id = created.json()["id"]

    response = api_client.put(
        f"/memories/{memory_id}",
        json={
            "content": "Updated Content",
            "importance": 5,
        },
    )

    assert response.status_code == 200
    assert response.json()["content"] == "Updated Content"
    assert response.json()["importance"] == 5


def test_update_nonexistent_memory_api(api_client):
    response = api_client.put(
        "/memories/9999",
        json={"content": "Updated Content"},
    )

    assert response.status_code == 404


def test_update_memory_without_fields_api(api_client):
    response = api_client.put(
        "/memories/1",
        json={},
    )

    assert response.status_code == 422


def test_delete_memory_api(api_client):
    created = api_client.post(
        "/memories",
        json={
            "content": "Memory to Delete",
            "category": "testing",
        },
    )

    memory_id = created.json()["id"]

    response = api_client.delete(f"/memories/{memory_id}")

    assert response.status_code == 200
    assert response.json()["memory_id"] == memory_id

    get_response = api_client.get(f"/memories/{memory_id}")

    assert get_response.status_code == 404


def test_delete_nonexistent_memory_api(api_client):
    response = api_client.delete("/memories/9999")

    assert response.status_code == 404


def test_create_memory_validation_api(api_client):
    response = api_client.post(
        "/memories",
        json={
            "content": "   ",
            "category": "programming",
        },
    )

    assert response.status_code == 422
