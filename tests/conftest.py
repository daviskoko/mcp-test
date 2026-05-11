import pytest_asyncio
from sqlalchemy import delete

from app.database import SessionLocal, init_db
from app.db_models import ItemRecord


@pytest_asyncio.fixture(autouse=True)
async def reset_database() -> None:
    await init_db()
    async with SessionLocal() as session:
        await session.execute(delete(ItemRecord))
        await session.commit()
