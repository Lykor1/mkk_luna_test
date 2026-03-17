from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.repositories.activity_repository import ActivityRepository
from app.repositories.building_repository import BuildingRepository
from app.repositories.organization_repository import OrganizationRepository
from app.services.activity_service import ActivityService
from app.services.building_service import BuildingService
from app.services.organization_service import OrganizationService


def get_organization_service(db: AsyncSession = Depends(get_db)) -> OrganizationService:
    organization_repository = OrganizationRepository(db)
    building_repository = BuildingRepository(db)

    return OrganizationService(organization_repository, building_repository)


def get_activity_service(db: AsyncSession = Depends(get_db)) -> ActivityService:
    activity_repository = ActivityRepository(db)
    return ActivityService(activity_repository)


def get_building_service(db: AsyncSession = Depends(get_db)) -> BuildingService:
    building_repository = BuildingRepository(db)
    return BuildingService(building_repository)
