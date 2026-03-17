from typing import Dict, Any

from app.db.models import Organization
from app.exceptions import BuildingNotFoundException, OrganizationNotFoundException, OrganizationByNameNotFoundException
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
            raise BuildingNotFoundException(id=building_id)

        organizations, total = await self.organization_repository.get_by_building(building_id, limit, offset)

        return {
            'total': total,
            'limit': limit,
            'offset': offset,
            'items': organizations,
        }

    async def get_by_id(self, organization_id: int) -> Organization:
        organization = await self.organization_repository.get_by_id(organization_id)
        if not organization:
            raise OrganizationNotFoundException(id=organization_id)

        return organization

    async def search_organizations(
            self,
            query: str,
            limit: int,
            offset: int
    ) -> Dict[str, Any]:
        organizations, total = await self.organization_repository.search_by_name(query, limit, offset)
        if not organizations:
            raise OrganizationByNameNotFoundException(name=query)

        return {
            'total': total,
            'limit': limit,
            'offset': offset,
            'items': organizations,
        }
