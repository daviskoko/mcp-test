from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session, init_db
from app.mcp import handle_mcp
from app.middleware import RequestContextMiddleware
from app.models import Item, ItemCreate, MCPRequest, MCPResponse
from app.services import ItemService


@asynccontextmanager
async def lifespan(_: FastAPI):
    await init_db()
    yield


app = FastAPI(title="FastAPI + MCP Coding Test", version="0.1.0", lifespan=lifespan)
app.add_middleware(RequestContextMiddleware)

item_service = ItemService()


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/items", response_model=list[Item])
async def list_items(session: AsyncSession = Depends(get_session)) -> list[Item]:
    return await item_service.list_items(session)


@app.post("/items", response_model=Item, status_code=201)
async def create_item(payload: ItemCreate, session: AsyncSession = Depends(get_session)) -> Item:
    return await item_service.create_item(session, payload)


@app.post("/mcp", response_model=MCPResponse)
async def mcp(request: MCPRequest) -> MCPResponse:
    return await handle_mcp(request)
