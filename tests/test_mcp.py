import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.mark.asyncio
async def test_mcp_initialize() -> None:
    payload = {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/mcp", json=payload)

    data = response.json()
    assert response.status_code == 200
    assert data["result"]["server"]["name"] == "fastapi-mcp-coding-test"


@pytest.mark.asyncio
async def test_mcp_tools_call_echo() -> None:
    payload = {
        "jsonrpc": "2.0",
        "id": "abc",
        "method": "tools/call",
        "params": {"name": "echo", "arguments": {"text": "hello"}},
    }

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/mcp", json=payload)

    data = response.json()
    assert response.status_code == 200
    assert data["result"]["content"][0]["text"] == "hello"


@pytest.mark.asyncio
async def test_mcp_method_not_found() -> None:
    payload = {"jsonrpc": "2.0", "id": 2, "method": "unknown/method", "params": {}}

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/mcp", json=payload)

    data = response.json()
    assert response.status_code == 200
    assert data["error"]["code"] == -32601
