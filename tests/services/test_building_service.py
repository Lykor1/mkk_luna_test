import pytest

from app.exceptions import BuildingNotGeoDataException, TwoFiltersException, BuildingByRadiusNotFound, \
    BuildingByBoxNotFound


@pytest.mark.asyncio
@pytest.mark.service
async def test_get_buildings_geo_by_radius_success(
        db_session,
        building_service,
        building,
        organization,
):
    result = await building_service.get_buildings_geo(
        lat=10.,
        lon=20.,
        radius=100,
        min_lat=None,
        max_lat=None,
        min_lon=None,
        max_lon=None,
        limit=10,
        offset=0,
    )

    assert result['total'] == 1
    assert result['limit'] == 10
    assert result['offset'] == 0
    assert len(result['items']) == 1
    assert result['items'][0].id == building.id


@pytest.mark.asyncio
@pytest.mark.service
async def test_get_buildings_geo_by_bbox_success(
        db_session,
        building_service,
        building,
):
    result = await building_service.get_buildings_geo(
        lat=None,
        lon=None,
        radius=None,
        min_lat=5.,
        max_lat=15.,
        min_lon=15.,
        max_lon=25.,
        limit=10,
        offset=0,
    )

    assert result['total'] == 1
    assert result['limit'] == 10
    assert result['offset'] == 0
    assert len(result['items']) == 1


@pytest.mark.asyncio
@pytest.mark.service
async def test_get_buildings_geo_no_filters(building_service):
    with pytest.raises(BuildingNotGeoDataException) as ex:
        await building_service.get_buildings_geo(
            lat=None,
            lon=None,
            radius=None,
            min_lat=None,
            max_lat=None,
            min_lon=None,
            max_lon=None,
            limit=10,
            offset=0,
        )

    assert 'необходимо ввести' in ex.value.message.lower()


@pytest.mark.asyncio
@pytest.mark.service
async def test_get_buildings_geo_two_filters(building_service):
    with pytest.raises(TwoFiltersException) as ex:
        await building_service.get_buildings_geo(
            lat=10.,
            lon=20.,
            radius=100,
            min_lat=5.,
            max_lat=15.,
            min_lon=15.,
            max_lon=25.,
            limit=10,
            offset=0,
        )

    assert 'использовать оба фильтра' in ex.value.message


@pytest.mark.asyncio
@pytest.mark.service
async def test_get_buildings_geo_radius_not_found(building_service):
    with pytest.raises(BuildingByRadiusNotFound) as ex:
        await building_service.get_buildings_geo(
            lat=50.,
            lon=50.,
            radius=1,
            min_lat=None,
            max_lat=None,
            min_lon=None,
            max_lon=None,
            limit=10,
            offset=0,
        )

    assert 'не найдено' in ex.value.message


@pytest.mark.asyncio
@pytest.mark.service
async def test_get_buildings_geo_bbox_not_found(building_service):
    with pytest.raises(BuildingByBoxNotFound) as ex:
        await building_service.get_buildings_geo(
            lat=None,
            lon=None,
            radius=None,
            min_lat=50.,
            max_lat=51.,
            min_lon=50.,
            max_lon=51.,
            limit=10,
            offset=0,
        )

    assert 'не найдено' in ex.value.message
