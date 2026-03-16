import pytest

from app.db.models import Organization
from app.repositories.activity_repository import ActivityRepository


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_activity_by_id(db_session, activity):
    repository = ActivityRepository(db_session)
    result = await repository.get_activity_by_id(activity.id)

    assert result is not None
    assert result.id == activity.id
    assert result.name == 'Test activity'


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_activity_by_id_not_found(db_session):
    repository = ActivityRepository(db_session)
    result = await repository.get_activity_by_id(999)

    assert result is None


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_organizations_by_activity(
        db_session,
        activity_with_organization,
        organization,
        phone,
):
    repository = ActivityRepository(db_session)
    organizations, total = await repository.get_organizations_by_activity(
        activity_id=activity_with_organization.id,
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
async def test_get_organizations_by_activity_pagination(db_session, activity, building):
    orgs = [
        Organization(name=f'Организация {i}', building_id=building.id, activities=[activity])
        for i in range(5)
    ]
    db_session.add_all(orgs)
    await db_session.commit()

    repository = ActivityRepository(db_session)

    organizations, total = await repository.get_organizations_by_activity(
        activity_id=activity.id,
        limit=2,
        offset=1,
    )

    assert total == 5
    assert len(organizations) == 2


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_organizations_by_activity_empty(db_session, activity):
    repository = ActivityRepository(db_session)

    organizations, total = await repository.get_organizations_by_activity(
        activity_id=activity.id,
        limit=10,
        offset=0,
    )

    assert total == 0
    assert len(organizations) == 0
