from typing import Tuple, List

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.db.models import Building, Organization


class BuildingRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, building_id: int) -> Building | None:
        stmt = select(Building).where(Building.id == building_id)
        result = await self.session.execute(stmt)

        return result.scalar_one_or_none()

    async def get_by_radius(
            self,
            lat: float,
            lon: float,
            radius_km: float,
            limit: int,
            offset: int
    ) -> Tuple[List[Building], int]:
        distance_expr = 6371 * func.acos(
            func.cos(
                func.radians(lat)
            ) * func.cos(
                func.radians(Building.latitude)
            ) * func.cos(
                func.radians(Building.longitude) - func.radians(lon)
            ) + func.sin(
                func.radians(lat)
            ) * func.sin(
                func.radians(Building.latitude)
            )
        )

        stmt = (
            select(Building)
            .where(distance_expr <= radius_km)
            .options(
                selectinload(Building.organizations).selectinload(Organization.phones),
                selectinload(Building.organizations).selectinload(Organization.activities)
            )
            .limit(limit)
            .offset(offset)
        )
        result = await self.session.execute(stmt, {'lat': lat, 'lon': lon})
        buildings = result.scalars().unique().all()

        count_stmt = select(func.count()).select_from(Building).where(distance_expr <= radius_km)
        total_result = await self.session.execute(count_stmt, {'lat': lat, 'lon': lon})
        total = total_result.scalar_one()

        return buildings, total

    async def get_by_bbox(
            self,
            min_lat: float,
            max_lat: float,
            min_lon: float,
            max_lon: float,
            limit: int,
            offset: int
    ) -> Tuple[List[Building], int]:
        stmt = (
            select(Building)
            .where(
                Building.latitude.between(min_lat, max_lat),
                Building.longitude.between(min_lon, max_lon)
            )
            .options(
                selectinload(Building.organizations).selectinload(Organization.phones),
                selectinload(Building.organizations).selectinload(Organization.activities)
            )
            .limit(limit)
            .offset(offset)
        )
        result = await self.session.execute(stmt)
        buildings = result.scalars().unique().all()

        count_stmt = select(func.count()).where(
            Building.latitude.between(min_lat, max_lat),
            Building.longitude.between(min_lon, max_lon),
        )

        total_result = await self.session.execute(count_stmt)
        total = total_result.scalar_one()

        return buildings, total
