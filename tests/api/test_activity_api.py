import pytest
from fastapi import status


@pytest.mark.asyncio
@pytest.mark.api
async def test_get_activity_organizations_success(
        client,
        activity_with_organization,
        organization,
        phone,
        headers
):
    response = await client.get(
        f'/activities/{activity_with_organization.id}/organizations?limit=10&offset=0',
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
async def test_get_activity_organizations_not_found(client, headers):
    response = await client.get(
        '/activities/999/organizations',
        headers=headers
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert 'не найдена' in response.json()['detail'].lower()


@pytest.mark.asyncio
@pytest.mark.api
async def test_get_activity_organizations_empty(client, activity, headers):
    response = await client.get(
        f'/activities/{activity.id}/organizations',
        headers=headers
    )

    assert response.status_code == status.HTTP_200_OK
    data = response.json()

    assert data['total'] == 0
    assert data['items'] == []
