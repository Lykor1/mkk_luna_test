from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Building


class BuildingRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, building_id: int) -> Building | None:
        stmt = select(Building).where(Building.id == building_id)
        result = await self.session.execute(stmt)

        return result.scalar_one_or_none()
