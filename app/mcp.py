import asyncio
from datetime import UTC, datetime
from typing import Any

from app.models import MCPError, MCPRequest, MCPResponse


def _ok(request_id: str | int | None, result: Any) -> MCPResponse:
    return MCPResponse(id=request_id, result=result)


def _err(request_id: str | int | None, code: int, message: str) -> MCPResponse:
    return MCPResponse(id=request_id, error=MCPError(code=code, message=message))


async def handle_mcp(request: MCPRequest) -> MCPResponse:
    """Minimal MCP-ish JSON-RPC handler for assessment purposes."""
    await asyncio.sleep(0.005)

    if request.jsonrpc != "2.0":
        return _err(request.id, -32600, "Invalid Request: jsonrpc must be '2.0'")

    method = request.method
    params = request.params or {}

    if method == "initialize":
        return _ok(
            request.id,
            {
                "server": {"name": "fastapi-mcp-coding-test", "version": "0.1.0"},
                "capabilities": {"tools": True},
            },
        )

    if method == "tools/list":
        return _ok(
            request.id,
            {
                "tools": [
                    {
                        "name": "echo",
                        "description": "Echoes input text",
                        "inputSchema": {
                            "type": "object",
                            "properties": {"text": {"type": "string"}},
                            "required": ["text"],
                        },
                    },
                    {
                        "name": "utc_now",
                        "description": "Returns current UTC time",
                        "inputSchema": {"type": "object", "properties": {}},
                    },
                ]
            },
        )

    if method == "tools/call":
        tool_name = params.get("name")
        arguments = params.get("arguments", {})

        if tool_name == "echo":
            text = arguments.get("text")
            if not isinstance(text, str):
                return _err(request.id, -32602, "Invalid params: 'text' must be a string")
            return _ok(request.id, {"content": [{"type": "text", "text": text}]})

        if tool_name == "utc_now":
            return _ok(request.id, {"content": [{"type": "text", "text": datetime.now(UTC).isoformat()}]})

        return _err(request.id, -32601, f"Tool not found: {tool_name}")

    return _err(request.id, -32601, f"Method not found: {method}")
