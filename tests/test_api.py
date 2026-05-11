import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.mark.asyncio
async def test_health_returns_ok() -> None:
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert "x-request-id" in response.headers
    assert "x-process-time-ms" in response.headers


@pytest.mark.asyncio
async def test_create_and_list_items() -> None:
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        create_response = await client.post("/items", json={"name": "assessment-item"})
        list_response = await client.get("/items")

    assert create_response.status_code == 201
    assert create_response.json()["name"] == "assessment-item"

    assert list_response.status_code == 200
    items = list_response.json()
    assert len(items) >= 1
    assert any(item["name"] == "assessment-item" for item in items)
