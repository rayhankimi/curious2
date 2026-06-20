from unittest.mock import AsyncMock, patch

import pytest
from fastapi.testclient import TestClient

from app.infrastructure.database.postgres import PostgresDB
from app.setup.app_factory import create_app


@pytest.fixture
def client():
    with (
        patch.object(PostgresDB, "connect", new_callable=AsyncMock),
        patch.object(PostgresDB, "disconnect", new_callable=AsyncMock),
    ):
        app = create_app()
        with TestClient(app) as c:
            yield c


def test_health_status_ok(client):
    response = client.get("/healthz")
    assert response.status_code == 200


def test_health_response_body(client):
    response = client.get("/healthz")
    body = response.json()
    assert body["status"] == "ok"
    assert "app_name" in body
    assert body["app_name"] == "Arial"
