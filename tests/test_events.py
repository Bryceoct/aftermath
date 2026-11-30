"""Verify HTTP responses and request validation for the events endpoint."""

from fastapi.testclient import TestClient
from app.main import app
import pytest
from app.database import initialize_database, get_database_path


def test_create_event_returns_validated_event(client):

    validated_event = {
        "service": " user-authentication ",
        "message": "   User authentication failed  ",
        "severity": "ERROR",
        "timestamp": "2026-11-27T18:15:00Z",
    }

    response = client.post("/events", json=validated_event)

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "service": "user-authentication",
        "message": "User authentication failed",
        "severity": "ERROR",
        "timestamp": "2026-11-27T18:15:00Z",
    }


def test_create_event_rejects_invalid_severity(client):

    invalid_severity = {
        "service": "payment-service",
        "message": "Payment provider request timed out after 5 seconds.",
        "severity": "DEBUG",
        "timestamp": "2026-11-28T18:15:00Z",
    }

    response = client.post("/events", json=invalid_severity)

    assert response.status_code == 422
    errors = response.json()["detail"]
    assert errors[0]["loc"] == ["body", "severity"]


def test_create_event_rejects_missing_service(client):

    missing_service = {
        "message": "Out of service.",
        "severity": "ERROR",
        "timestamp": "2026-12-23T15:50:00Z",
    }

    response = client.post("/events", json=missing_service)
    assert response.status_code == 422
    errors = response.json()["detail"]
    assert errors[0]["loc"] == ["body", "service"]
    assert errors[0]["type"] == "missing"


def test_create_event_rejects_blank_message(client):

    blank_message_event = {
        "service": "inventory-service.",
        "message": " ",
        "severity": "ERROR",
        "timestamp": "2026-10-21T12:00:00Z",
    }

    response = client.post("/events", json=blank_message_event)
    assert response.status_code == 422
    errors = response.json()["detail"]
    assert errors[0]["loc"] == ["body", "message"]
    assert errors[0]["type"] == "string_too_short"


def test_create_event_rejects_timestamp_without_timezone(client):

    no_timezone_event = {
        "service": "inventory-service.",
        "message": "inventory out of service. ",
        "severity": "ERROR",
        "timestamp": "2026-10-21T12:00:00",
    }

    response = client.post("/events", json=no_timezone_event)
    assert response.status_code == 422
    errors = response.json()["detail"]
    assert errors[0]["loc"] == ["body", "timestamp"]
    assert errors[0]["type"] == "timezone_aware"


@pytest.fixture
def client(tmp_path):
    database_path = tmp_path / "test.db"
    initialize_database(database_path)

    def override_database_path():
        return database_path

    app.dependency_overrides[get_database_path] = override_database_path

    try:
        with TestClient(app) as test_clients:
            yield test_clients
    finally:
        app.dependency_overrides.pop(get_database_path, None)
