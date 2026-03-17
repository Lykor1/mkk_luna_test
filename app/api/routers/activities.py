from typing import Annotated

from fastapi import APIRouter, Query, Depends, HTTPException, status

from app.api.dependencies import get_activity_service
from app.core.security import get_api_key
from app.exceptions import ActivityNotFoundException
from app.schemas.organization import OrganizationResponse
from app.schemas.pagination import PaginatedResponse
from app.services.activity_service import ActivityService

router = APIRouter(
    prefix="/activities",
    tags=["activities"]
)


@router.get(
    '/{activity_id}/organizations',
    response_model=PaginatedResponse[OrganizationResponse],
    summary='Получить список организаций с определённым видом деятельности',
    description='Возвращает список организаций по указанному виду деятельности или пустой список'
)
async def get_activity_organizations(
        activity_id: int,
        limit: Annotated[int, Query(ge=1, le=100)] = 20,
        offset: Annotated[int, Query(ge=0)] = 0,
        service: ActivityService = Depends(get_activity_service),
        api_key: str = Depends(get_api_key)
) -> PaginatedResponse[OrganizationResponse]:
    try:
        return await service.get_organizations_by_activity(
            activity_id=activity_id,
            limit=limit,
            offset=offset,
        )
    except ActivityNotFoundException as ex:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=ex.message
        )
