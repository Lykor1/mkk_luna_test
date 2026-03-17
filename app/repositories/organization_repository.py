from typing import List, Tuple

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.db.models import Organization


class OrganizationRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_building(
            self,
            building_id: int,
            limit: int,
            offset: int
    ) -> Tuple[List[Organization]]:
        stmt = (
            select(Organization)
            .where(Organization.building_id == building_id)
            .options(
                selectinload(Organization.phones),
                selectinload(Organization.activities),
            )
            .limit(limit)
            .offset(offset)
        )
        result = await self.session.execute(stmt)
        organizations = result.scalars().all()

        count_stmt = select(func.count()).where(Organization.building_id == building_id)
        total_result = await self.session.execute(count_stmt)
        total = total_result.scalar_one()

        return organizations, total

    async def get_by_id(self, organization_id: int) -> Organization | None:
        stmt = (
            select(Organization)
            .where(Organization.id == organization_id)
            .options(
                selectinload(Organization.phones),
                selectinload(Organization.activities),
                selectinload(Organization.building))
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def search_by_name(
            self,
            query: str,
            limit: int,
            offset: int
    ) -> Tuple[List[Organization]]:
        stmt = (
            select(Organization)
            .where(Organization.name.ilike(f'%{query}%'))
            .options(
                selectinload(Organization.phones),
                selectinload(Organization.activities),
            )
            .limit(limit)
            .offset(offset)
        )
        result = await self.session.execute(stmt)
        organizations = result.scalars().all()

        count_stmt = select(func.count()).where(Organization.name.ilike(f'%{query}%'))
        total_result = await self.session.execute(count_stmt)
        total = total_result.scalar_one()

        return organizations, total
