import pytest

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
