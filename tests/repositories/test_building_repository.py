import pytest

from app.db.models import Building
from app.repositories.building_repository import BuildingRepository


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_building_by_id(db_session, building):
    repository = BuildingRepository(db_session)
    result = await repository.get_by_id(building.id)

    assert result is not None
    assert result.id == building.id
    assert result.address == building.address


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_building_by_id_not_found(db_session):
    repository = BuildingRepository(db_session)
    result = await repository.get_by_id(999)

    assert result is None


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_building_by_radius_success(db_session, building, organization, phone, activity_with_organization):
    repository = BuildingRepository(db_session)
    buildings, total = await repository.get_by_radius(
        lat=10.,
        lon=20.,
        radius_km=100,
        limit=10,
        offset=0
    )

    assert total == 1
    assert len(buildings) == 1

    bldg = buildings[0]
    assert bldg.id == building.id
    assert len(bldg.organizations) == 1
    assert len(bldg.organizations[0].phones) == 1
    assert len(bldg.organizations[0].activities) == 1


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_building_by_radius_no_result(db_session):
    repository = BuildingRepository(db_session)
    buildings, total = await repository.get_by_radius(
        lat=50.,
        lon=50.,
        radius_km=1,
        limit=10,
        offset=0,
    )

    assert total == 0
    assert len(buildings) == 0


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_building_by_radius_pagination(db_session):
    buildings = [
        Building(address=f'Адрес {i}', latitude=10.0, longitude=20.0)
        for i in range(5)
    ]
    db_session.add_all(buildings)
    await db_session.commit()

    repository = BuildingRepository(db_session)
    result_buildings, total = await repository.get_by_radius(
        lat=10.,
        lon=20.,
        radius_km=100,
        limit=2,
        offset=1,
    )

    assert total == 5
    assert len(result_buildings) == 2


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_building_by_bbox_success(db_session, building, organization, phone, activity_with_organization):
    repository = BuildingRepository(db_session)
    buildings, total = await repository.get_by_bbox(
        min_lat=5.,
        max_lat=15.,
        min_lon=15.,
        max_lon=25.,
        limit=10,
        offset=0,
    )

    assert total == 1
    assert len(buildings) == 1

    bldg = buildings[0]
    assert bldg.id == building.id
    assert len(bldg.organizations) == 1


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_building_by_bbox_no_results(db_session):
    repository = BuildingRepository(db_session)
    buildings, total = await repository.get_by_bbox(
        min_lat=50.,
        max_lat=51.,
        min_lon=50.,
        max_lon=51.,
        limit=10,
        offset=0,
    )

    assert total == 0
    assert len(buildings) == 0


@pytest.mark.asyncio
@pytest.mark.repository
async def test_get_building_by_bbox_pagination(db_session):
    buildings = [
        Building(address=f'Адрес {i}', latitude=10.0 + i * 0.1, longitude=20.0 + i * 0.1)
        for i in range(5)
    ]
    db_session.add_all(buildings)
    await db_session.commit()

    repository = BuildingRepository(db_session)

    result_buildings, total = await repository.get_by_bbox(
        min_lat=5.,
        max_lat=15.,
        min_lon=15.,
        max_lon=25.,
        limit=2,
        offset=1,
    )

    assert total == 5
    assert len(result_buildings) == 2
