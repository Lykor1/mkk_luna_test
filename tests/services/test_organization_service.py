import pytest
from fastapi import HTTPException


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
    with pytest.raises(HTTPException) as exc_info:
        await organization_service.get_organizations_by_building(
            building_id=999,
            limit=10,
            offset=0,
        )

    assert exc_info.value.status_code == 404
    assert 'не найдено' in exc_info.value.detail.lower()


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
    with pytest.raises(HTTPException) as e:
        await organization_service.get_by_id(999)

    assert e.value.status_code == 404
    assert 'не найдено' in e.value.detail.lower()
