from typing import List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.db.models import Organization


class OrganizationRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_building(self, building_id: int) -> List[Organization]:
        stmt = select(Organization).where(Organization.building_id == building_id).options(
            selectinload(Organization.phones),
            selectinload(Organization.activities),
        )
        result = await self.session.execute(stmt)

        return result.scalars().unique().all()
