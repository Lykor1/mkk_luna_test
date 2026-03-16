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
