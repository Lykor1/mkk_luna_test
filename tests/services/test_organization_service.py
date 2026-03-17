import pytest
from fastapi import HTTPException

from app.exceptions import BuildingNotFoundException, OrganizationNotFoundException, OrganizationByNameNotFoundException


@pytest.mark.asyncio
@pytest.mark.service
async def test_get_organizations_by_building_success(db_session, organization_service, building, organization):
    result = await organization_service.get_organizations_by_building(
        building_id=building.id,
        limit=10,
        offset=0,
    )

    assert result['total'] == 1
    assert result['limit'] == 10
    assert result['offset'] == 0
    assert len(result['items']) == 1
    assert result['items'][0].name == 'Test organization'


@pytest.mark.asyncio
@pytest.mark.service
async def test_get_organizations_by_building_not_found(organization_service):
    with pytest.raises(BuildingNotFoundException) as ex:
        await organization_service.get_organizations_by_building(
            building_id=999,
            limit=10,
            offset=0,
        )

    assert 'не найдено' in ex.value.message


@pytest.mark.asyncio
@pytest.mark.service
async def test_get_organizations_empty_list(db_session, organization_service, building):
    result = await organization_service.get_organizations_by_building(
        building_id=building.id,
        limit=10,
        offset=0,
    )

    assert result['total'] == 0
    assert result['items'] == []


@pytest.mark.asyncio
@pytest.mark.service
async def test_get_organization_by_id_success(
        db_session,
        organization_service,
        organization
):
    result = await organization_service.get_by_id(organization.id)

    assert result is not None
    assert result.id == organization.id
    assert result.name == 'Test organization'


@pytest.mark.asyncio
@pytest.mark.service
async def test_get_organization_by_id_not_found(organization_service):
    with pytest.raises(OrganizationNotFoundException) as ex:
        await organization_service.get_by_id(999)

    assert 'не найдена' in ex.value.message


@pytest.mark.asyncio
@pytest.mark.service
async def test_search_organizations_success(db_session, organization, organization_service):
    result = await organization_service.search_organizations(
        query='Test',
        limit=10,
        offset=0,
    )

    assert result['total'] == 1
    assert result['limit'] == 10
    assert result['offset'] == 0
    assert len(result['items']) == 1
    assert result['items'][0].name == 'Test organization'

@pytest.mark.asyncio
@pytest.mark.service
async def test_search_organizations_not_found(organization_service):
    with pytest.raises(OrganizationByNameNotFoundException) as ex:
        await organization_service.search_organizations(
            query='NotFound',
            limit=10,
            offset=0,
        )

    assert 'не найдена' in ex.value.message
