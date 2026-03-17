import pytest

from app.db.models import Organization
from app.repositories.organization_repository import OrganizationRepository


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_organizations_by_building(
        db_session,
        building,
        organization,
        phone,
        activity_with_organization,
):
    repository = OrganizationRepository(db_session)
    organizations, total = await repository.get_by_building(
        building_id=building.id,
        limit=10,
        offset=0,
    )

    assert total == 1
    assert len(organizations) == 1

    org = organizations[0]

    assert org.id == organization.id
    assert len(org.phones) == 1
    assert len(org.activities) == 1


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_organizations_pagination(db_session, building):
    orgs = [
        Organization(name=f'Организация {i}', building_id=building.id)
        for i in range(5)
    ]

    db_session.add_all(orgs)
    await db_session.commit()

    repository = OrganizationRepository(db_session)

    organizations, total = await repository.get_by_building(
        building_id=building.id,
        limit=2,
        offset=1,
    )

    assert total == 5
    assert len(organizations) == 2


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_organization_by_id(db_session, organization, phone, activity_with_organization):
    repository = OrganizationRepository(db_session)
    result = await repository.get_by_id(organization.id)

    assert result is not None
    assert result.id == organization.id
    assert result.name == 'Test organization'
    assert len(result.phones) == 1
    assert len(result.activities) == 1


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_organization_by_id_not_found(db_session):
    repository = OrganizationRepository(db_session)
    result = await repository.get_by_id(999)

    assert result is None


@pytest.mark.asyncio
@pytest.mark.repository
async def test_search_by_name_success(db_session, organization, phone, activity_with_organization):
    repository = OrganizationRepository(db_session)
    organizations, total = await repository.search_by_name(
        query='Test',
        limit=10,
        offset=0,
    )

    assert total == 1
    assert len(organizations) == 1
    assert organizations[0].id == organization.id
    assert len(organizations[0].phones) == 1
    assert len(organizations[0].activities) == 1


@pytest.mark.asyncio
@pytest.mark.repository
async def test_search_by_name_case_insensitive(db_session, organization):
    repository = OrganizationRepository(db_session)
    organizations, total = await repository.search_by_name(
        query='test',
        limit=10,
        offset=0,
    )

    assert total == 1
    assert len(organizations) == 1


@pytest.mark.asyncio
@pytest.mark.repository
async def test_search_by_name_partial_match(db_session, organization):
    repository = OrganizationRepository(db_session)
    organizations, total = await repository.search_by_name(
        query='organ',
        limit=10,
        offset=0,
    )

    assert total == 1
    assert len(organizations) == 1


@pytest.mark.asyncio
@pytest.mark.repository
async def test_search_by_name_not_found(db_session, organization):
    repository = OrganizationRepository(db_session)
    organizations, total = await repository.search_by_name(
        query='NotFound',
        limit=10,
        offset=0,
    )

    assert total == 0
    assert len(organizations) == 0


@pytest.mark.asyncio
@pytest.mark.repository
async def test_search_by_name_pagination(db_session, building):
    orgs = [
        Organization(name=f'Организация {i}', building_id=building.id)
        for i in range(5)
    ]

    db_session.add_all(orgs)
    await db_session.commit()

    repository = OrganizationRepository(db_session)

    organizations, total = await repository.search_by_name(
        query='Организация',
        limit=2,
        offset=1,
    )

    assert total == 5
    assert len(organizations) == 2
