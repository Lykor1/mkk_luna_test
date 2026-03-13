from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.repositories.building_repository import BuildingRepository
from app.repositories.organization_repository import OrganizationRepository
from app.services.organization_service import OrganizationService


def get_organization_service(db: AsyncSession = Depends(get_db)) -> OrganizationService:
    organization_repository = OrganizationRepository(db)
    building_repository = BuildingRepository(db)

    return OrganizationService(organization_repository, building_repository)
