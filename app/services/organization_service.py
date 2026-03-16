from typing import Dict, Any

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
    ) -> Dict[str, Any]:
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

    async def get_by_id(self, organization_id: int)->Organization:
        organization = await self.organization_repository.get_by_id(organization_id)
        if not organization:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f'Организации с таким ID={organization_id} не найдено'
            )

        return organization