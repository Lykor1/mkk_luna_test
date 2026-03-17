import pytest_asyncio

from app.core.config import settings
from app.db.models import Building, Organization, Phone, Activity, organization_activity
from app.repositories.activity_repository import ActivityRepository
from app.repositories.building_repository import BuildingRepository
from app.repositories.organization_repository import OrganizationRepository
from app.services.activity_service import ActivityService
from app.services.building_service import BuildingService
from app.services.organization_service import OrganizationService


@pytest_asyncio.fixture
async def building(db_session):
    building = Building(
        address='Test address',
        latitude=10.0,
        longitude=20.0,
    )
    db_session.add(building)
    await db_session.commit()
    await db_session.refresh(building)
    return building


@pytest_asyncio.fixture
async def organization(db_session, building):
    organization = Organization(
        name='Test organization',
        building_id=building.id,
    )
    db_session.add(organization)
    await db_session.commit()
    await db_session.refresh(organization)
    return organization


@pytest_asyncio.fixture
async def phone(db_session, organization):
    phone = Phone(
        phone_number='8-800-555-35-35',
        organization_id=organization.id,
    )
    db_session.add(phone)
    await db_session.commit()
    return phone


@pytest_asyncio.fixture
async def activity(db_session):
    activity = Activity(
        name='Test activity',
        level=0,
    )
    db_session.add(activity)
    await db_session.commit()
    await db_session.refresh(activity)
    return activity


@pytest_asyncio.fixture
async def activity_with_organization(db_session, activity, organization):
    await db_session.execute(
        organization_activity.insert().values(
            organization_id=organization.id,
            activity_id=activity.id
        )
    )
    await db_session.commit()

    await db_session.refresh(activity, attribute_names=['organizations'])
    return activity


@pytest_asyncio.fixture
async def organization_service(db_session):
    return OrganizationService(
        organization_repository=OrganizationRepository(db_session),
        building_repository=BuildingRepository(db_session),
    )


@pytest_asyncio.fixture
async def activity_service(db_session):
    return ActivityService(
        activity_repository=ActivityRepository(db_session),
    )


@pytest_asyncio.fixture
async def headers():
    return {'X-API-Key': settings.API_KEY}


@pytest_asyncio.fixture
def building_service(db_session):
    return BuildingService(
        building_repository=BuildingRepository(db_session),
    )
