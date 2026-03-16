from typing import Annotated

from fastapi import APIRouter, Depends, Query
from starlette import status

from app.api.dependencies import get_organization_service
from app.core.security import get_api_key
from app.schemas.organization import OrganizationResponse
from app.schemas.pagination import PaginatedResponse
from app.services.organization_service import OrganizationService

router = APIRouter(
    prefix="/buildings",
    tags=["buildings"],
)


@router.get(
    '/{building_id}/organizations',
    response_model=PaginatedResponse[OrganizationResponse],
    status_code=status.HTTP_200_OK,
    summary='Получить список организаций в здании',
    description='Возвращает список организаций в здании по ID здания или пустой список'
)
async def get_building_organizations(
        building_id: int,
        limit: Annotated[int, Query(ge=1, le=100)] = 20,
        offset: Annotated[int, Query(ge=0)] = 0,
        service: OrganizationService = Depends(get_organization_service),
        api_key: str = Depends(get_api_key)
)->PaginatedResponse[OrganizationResponse]:
    return await service.get_organizations_by_building(
        building_id=building_id,
        limit=limit,
        offset=offset,
    )
