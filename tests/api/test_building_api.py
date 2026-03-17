import pytest
from fastapi import status


@pytest.mark.asyncio
@pytest.mark.api
async def test_get_building_organizations_success(
        client,
        building,
        organization,
        phone,
        activity,
        headers
):
    response = await client.get(
        f'/buildings/{building.id}/organizations?limit=10&offset=0',
        headers=headers,
    )

    assert response.status_code == status.HTTP_200_OK
    data = response.json()

    assert data['total'] == 1
    assert data['limit'] == 10
    assert data['offset'] == 0
    assert data['items'][0]['name'] == 'Test organization'


@pytest.mark.asyncio
@pytest.mark.api
async def test_get_building_organizations_not_found(client, headers):
    response = await client.get(
        '/buildings/999/organizations',
        headers=headers
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert 'не найдено' in response.json()['detail'].lower()


@pytest.mark.asyncio
@pytest.mark.api
async def test_get_building_organizations_empty(client, building, headers):
    response = await client.get(
        f'/buildings/{building.id}/organizations',
        headers=headers
    )

    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data['total'] == 0
    assert data['items'] == []

@pytest.mark.asyncio
@pytest.mark.api
async def test_get_buildings_geo_by_radius_success(
        client,
        building,
        organization,
        phone,
        activity_with_organization,
        headers
):
    response = await client.get(
        '/buildings/geo?lat=10.0&lon=20.0&radius=100&limit=10&offset=0',
        headers=headers,
    )

    assert response.status_code == status.HTTP_200_OK
    data = response.json()

    assert data['total'] == 1
    assert data['limit'] == 10
    assert data['offset'] == 0
    assert len(data['items']) == 1
    assert data['items'][0]['address'] == 'Test address'
    assert len(data['items'][0]['organizations']) == 1


@pytest.mark.asyncio
@pytest.mark.api
async def test_get_buildings_geo_by_bbox_success(client, building, headers):
    response = await client.get(
        '/buildings/geo?min_lat=5.0&max_lat=15.0&min_lon=15.0&max_lon=25.0&limit=10&offset=0',
        headers=headers,
    )

    assert response.status_code == status.HTTP_200_OK
    data = response.json()

    assert data['total'] == 1
    assert len(data['items']) == 1


@pytest.mark.asyncio
@pytest.mark.api
async def test_get_buildings_geo_no_filters(client, headers):
    response = await client.get(
        '/buildings/geo?limit=10&offset=0',
        headers=headers,
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert 'необходимо ввести' in response.json()['detail'].lower()


@pytest.mark.asyncio
@pytest.mark.api
async def test_get_buildings_geo_two_filters(client, headers):
    response = await client.get(
        '/buildings/geo?lat=10.0&lon=20.0&radius=100&min_lat=5.0&max_lat=15.0&min_lon=15.0&max_lon=25.0',
        headers=headers,
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.asyncio
@pytest.mark.api
async def test_get_buildings_geo_radius_not_found(client, headers):
    response = await client.get(
        '/buildings/geo?lat=50.0&lon=50.0&radius=1&limit=10&offset=0',
        headers=headers,
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert 'не найдено' in response.json()['detail'].lower()


@pytest.mark.asyncio
@pytest.mark.api
async def test_get_buildings_geo_bbox_not_found(client, headers):
    response = await client.get(
        '/buildings/geo?min_lat=50.0&max_lat=51.0&min_lon=50.0&max_lon=51.0&limit=10&offset=0',
        headers=headers,
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND


@pytest.mark.asyncio
@pytest.mark.api
async def test_get_buildings_geo_pagination(client, building, headers):
    response = await client.get(
        '/buildings/geo?lat=10.0&lon=20.0&radius=100&limit=1&offset=0',
        headers=headers,
    )

    assert response.status_code == status.HTTP_200_OK
    data = response.json()

    assert data['limit'] == 1
    assert data['offset'] == 0