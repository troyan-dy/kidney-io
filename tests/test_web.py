"""Tests for the FastAPI HTTP service."""

from fastapi.testclient import TestClient

from kidney_io.web import app

client = TestClient(app)


def test_get_event_returns_null() -> None:
    response = client.get("/analis/sample-id")
    assert response.status_code == 200
    assert response.json() is None


def test_openapi_schema_exposes_analis_route() -> None:
    schema = app.openapi()
    route = schema["paths"]["/analis/{analis_id}"]["get"]
    assert route["operationId"] == "get_event_analis__analis_id__get"
