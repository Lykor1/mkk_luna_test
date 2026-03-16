from typing import List

from fastapi import HTTPException, status

from app.db.models import Organization
from app.repositories.building_repository import BuildingRepository
from app.repositories.organization_repository import OrganizationRepository


class OrganizationService:

    def __init__(self, organization_repository: OrganizationRepository, building_repository: BuildingRepository):
        self.organization_repository = organization_repository
        self.building_repository = building_repository

    async def get_organizations_by_building(
            self,
            building_id: int,
            limit: int,
            offset: int,
    ) -> List[Organization]:
        building = await self.building_repository.get_by_id(building_id)
        if not building:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f'Здание с ID={building_id} не найдено'
            )

        organizations, total = await self.organization_repository.get_by_building(building_id, limit, offset)

        return {
            'total': total,
            'limit': limit,
            'offset': offset,
            'items': organizations,
        }
