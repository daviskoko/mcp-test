import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.mark.asyncio
async def test_middleware_sets_expected_headers() -> None:
    request_id = "test-request-id-123"

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/health", headers={"x-request-id": request_id})

    assert response.status_code == 200
    assert response.headers["x-request-id"] == request_id

    process_time = float(response.headers["x-process-time-ms"])
    assert process_time >= 0.0
