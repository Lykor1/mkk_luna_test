import pytest_asyncio

from app.db.models import Building, Organization, Phone, Activity
from app.repositories.building_repository import BuildingRepository
from app.repositories.organization_repository import OrganizationRepository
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
async def activity(db_session, organization):
    activity = Activity(
        name='Test activity',
        level=0,
        organizations=[organization]
    )
    db_session.add(activity)

    await db_session.commit()
    return activity


@pytest_asyncio.fixture
async def organization_service(db_session):
    return OrganizationService(
        organization_repository=OrganizationRepository(db_session),
        building_repository=BuildingRepository(db_session),
    )
