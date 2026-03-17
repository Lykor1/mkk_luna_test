from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status, Query

from app.api.dependencies import get_organization_service
from app.core.security import get_api_key
from app.exceptions import OrganizationNotFoundException, OrganizationByNameNotFoundException
from app.schemas.organization import OrganizationResponse
from app.schemas.pagination import PaginatedResponse
from app.services.organization_service import OrganizationService

router = APIRouter(
    prefix="/organizations",
    tags=["organizations"]
)


@router.get(
    '/search',
    response_model=PaginatedResponse[OrganizationResponse],
    summary='Получить список организаций по названию',
    description='Возвращает список организаций с совпадением поискового слова в названии или пустой список'
)
async def search_organizations(
        query: Annotated[str, Query(min_length=1)],
        limit: Annotated[int, Query(ge=1, le=100)] = 20,
        offset: Annotated[int, Query(ge=0)] = 0,
        service: OrganizationService = Depends(get_organization_service),
        api_key: str = Depends(get_api_key)
) -> PaginatedResponse[OrganizationResponse]:
    try:
        return await service.search_organizations(query=query, limit=limit, offset=offset)
    except OrganizationByNameNotFoundException as ex:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=ex.message
        )


@router.get(
    '/{organization_id}',
    response_model=OrganizationResponse,
    summary='Получить информацию об организации',
    description='Получить информацию об организации по ID или None'
)
async def get_organization_by_id(
        organization_id: int,
        service: OrganizationService = Depends(get_organization_service),
        api_key: str = Depends(get_api_key)
):
    try:
        return await service.get_by_id(organization_id=organization_id)
    except OrganizationNotFoundException as ex:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=ex.message
        )
