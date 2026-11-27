"""Verify HTTP responses and request validation for the events endpoint."""

from fastapi.testclient import TestClient
from app.main import app


def test_create_event_returns_validated_event():

    client = TestClient(app)

    validated_events = {
        "service": " user-authentication ",
        "message": "   User authentication failed  ",
        "severity": "ERROR",
        "timestamp": "2026-11-27T18:15:00Z",
    }

    response = client.post("/events", json=validated_events)

    assert response.status_code == 200
    assert response.json() == {
        "service": "user-authentication",
        "message": "User authentication failed",
        "severity": "ERROR",
        "timestamp": "2026-11-27T18:15:00Z",
    }


def test_create_event_rejects_invalid_severity():

    client = TestClient(app)

    invalid_event = {
        "service": "payment-service",
        "message": "Payment provider request timed out after 5 seconds.",
        "severity": "DEBUG",
        "timestamp": "2026-11-28T18:15:00Z",
    }

    response = client.post("/events", json=invalid_event)

    assert response.status_code == 422
    errors = response.json()["detail"]
    assert errors[0]["loc"] == ["body", "severity"]
