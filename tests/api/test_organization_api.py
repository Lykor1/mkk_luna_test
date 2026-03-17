import pytest

from fastapi import status


@pytest.mark.asyncio
@pytest.mark.api
async def test_get_organization_by_id_success(
        client,
        organization,
        phone,
        activity_with_organization,
        headers
):
    response = await client.get(
        f'organizations/{organization.id}',
        headers=headers,
    )

    assert response.status_code == status.HTTP_200_OK
    data = response.json()

    assert data['id'] == organization.id
    assert data['name'] == 'Test organization'
    assert len(data['phones']) == 1
    assert len(data['activities']) == 1


@pytest.mark.asyncio
@pytest.mark.api
async def test_get_organization_by_id_not_found(client, headers):
    response = await client.get(
        'organizations/999',
        headers=headers,
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert 'не найдена' in response.json()['detail'].lower()


@pytest.mark.asyncio
@pytest.mark.api
async def test_search_organizations_success(
        client,
        organization,
        phone,
        activity_with_organization,
        headers
):
    response = await client.get(
        '/organizations/search?query=Test&limit=10&offset=0',
        headers=headers,
    )

    assert response.status_code == status.HTTP_200_OK
    data = response.json()

    assert data['total'] == 1
    assert data['limit'] == 10
    assert data['offset'] == 0
    assert len(data['items']) == 1
    assert data['items'][0]['name'] == 'Test organization'


@pytest.mark.asyncio
@pytest.mark.api
async def test_search_organizations_not_found(client, headers):
    response = await client.get(
        '/organizations/search?query=NonExistent',
        headers=headers,
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert 'не найдена' in response.json()['detail'].lower()


@pytest.mark.asyncio
@pytest.mark.api
async def test_search_organizations_empty_query(client, headers):
    response = await client.get(
        '/organizations/search?query=',
        headers=headers,
    )

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT
