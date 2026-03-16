import pytest
from fastapi import status

from app.core.config import settings


@pytest.mark.asyncio
async def test_get_building_organizations_success(client, building, organization, phone, activity):
    response = await client.get(
        f'/buildings/{building.id}/organizations?limit=10&offset=0',
        headers={'X-API-Key': settings.API_KEY},
    )

    assert response.status_code == status.HTTP_200_OK
    data = response.json()

    assert data['total'] == 1
    assert data['limit'] == 10
    assert data['offset'] == 0
    assert data['items'][0]['name'] == 'Test organization'


@pytest.mark.asyncio
async def test_get_building_organizations_not_found(client):
    response = await client.get(
        '/buildings/999/organizations',
        headers={'X-API-Key': settings.API_KEY}
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert 'не найдено' in response.json()['detail'].lower()


@pytest.mark.asyncio
async def test_get_building_organizations_empty(client, building):
    # Здание есть, организаций нет
    response = await client.get(
        f'/buildings/{building.id}/organizations',
        headers={'X-API-Key': settings.API_KEY}
    )

    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data['total'] == 0
    assert data['items'] == []
