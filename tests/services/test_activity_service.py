import pytest
from fastapi import HTTPException

from app.exceptions import ActivityNotFoundException


@pytest.mark.asyncio
@pytest.mark.service
async def test_get_organizations_by_activity_success(
        db_session,
        activity_service,
        activity_with_organization,
        organization
):
    result = await activity_service.get_organizations_by_activity(
        activity_id=activity_with_organization.id,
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
async def test_get_organizations_by_activity_not_found(activity_service):
    with pytest.raises(ActivityNotFoundException) as ex:
        await activity_service.get_organizations_by_activity(
            activity_id=999,
            limit=10,
            offset=0,
        )

    assert 'не найдена' in ex.value.message


@pytest.mark.asyncio
@pytest.mark.service
async def test_get_organizations_by_activity_empty_list(
        db_session,
        activity_service,
        activity,
):
    result = await activity_service.get_organizations_by_activity(
        activity_id=activity.id,
        limit=10,
        offset=0,
    )

    assert result['total'] == 0
    assert result['items'] == []
