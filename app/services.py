from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db_models import ItemRecord
from app.models import Item, ItemCreate


class ItemService:
    """Async service backed by a relational database."""

    async def list_items(self, session: AsyncSession) -> list[Item]:
        result = await session.execute(select(ItemRecord).order_by(ItemRecord.id.asc()))
        records = result.scalars().all()
        return [Item(id=row.id, name=row.name, created_at=row.created_at) for row in records]

    async def create_item(self, session: AsyncSession, data: ItemCreate) -> Item:
        record = ItemRecord(name=data.name, created_at=datetime.now(UTC))
        session.add(record)
        await session.commit()
        await session.refresh(record)
        return Item(id=record.id, name=record.name, created_at=record.created_at)
