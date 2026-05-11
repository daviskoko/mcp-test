# FastAPI + MCP Coding Test

A minimal coding-assessment project showing:
- FastAPI endpoints
- Async service logic
- Request middleware
- A lightweight MCP-style JSON-RPC interface
- Persistent storage with async SQLAlchemy (SQLite/PostgreSQL)

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

## Database

By default, the app uses SQLite at `./app.db`.

To use PostgreSQL, set `DATABASE_URL` before starting the server:

```bash
export DATABASE_URL='postgresql+asyncpg://postgres:postgres@localhost:5432/assessment_db'
uvicorn app.main:app --reload
```

## Migrations (Alembic)

Apply migrations:

```bash
alembic upgrade head
```

Create a new migration after model changes:

```bash
alembic revision --autogenerate -m "describe change"
alembic upgrade head
```

Open:
- `GET /health`
- `GET /items`
- `POST /items`
- `POST /mcp`

## MCP examples

Initialize:

```bash
curl -s http://127.0.0.1:8000/mcp \
  -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}' | jq
```

List tools:

```bash
curl -s http://127.0.0.1:8000/mcp \
  -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}' | jq
```

Call echo tool:

```bash
curl -s http://127.0.0.1:8000/mcp \
  -H 'content-type: application/json' \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"echo","arguments":{"text":"hello"}}}' | jq
```

## Test

```bash
pytest -q
```
