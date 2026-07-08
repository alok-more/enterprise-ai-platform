"""
Tests for the health-check endpoints.

Note: this uses FastAPI's TestClient, which runs requests against the app
in-process (no real network socket). This is standard for testing FastAPI
apps and will remain our pattern even once we're testing endpoints that
touch a real (test) database in later milestones.
"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check_returns_ok() -> None:
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_version_returns_version_string() -> None:
    response = client.get("/api/v1/version")

    assert response.status_code == 200
    body = response.json()
    assert "version" in body
    assert isinstance(body["version"], str)
