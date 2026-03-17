from typing import Annotated

from fastapi import APIRouter, Depends, Query, HTTPException, status

from app.api.dependencies import get_organization_service, get_building_service
from app.core.security import get_api_key
from app.exceptions import BuildingNotFoundException, BuildingNotGeoDataException, BuildingByRadiusNotFound, \
    BuildingByBoxNotFound, TwoFiltersException
from app.schemas.building import BuildingWithOrganizationsResponse, GetBuildingsGeoParams
from app.schemas.organization import OrganizationResponse
from app.schemas.pagination import PaginatedResponse
from app.services.building_service import BuildingService
from app.services.organization_service import OrganizationService

router = APIRouter(
    prefix="/buildings",
    tags=["buildings"],
)


@router.get(
    '/geo',
    response_model=PaginatedResponse[BuildingWithOrganizationsResponse],
    summary='Получить список зданий и организаций в них',
    description='Возвращает список зданий и организаций в них в указанном радиусе или области или пустой список'
)
async def get_buildings_geo(
        params: Annotated[GetBuildingsGeoParams, Depends()],
        limit: Annotated[int, Query(ge=1, le=100)] = 20,
        offset: Annotated[int, Query(ge=0)] = 0,
        service: BuildingService = Depends(get_building_service),
        api_key: str = Depends(get_api_key),
) -> PaginatedResponse[BuildingWithOrganizationsResponse]:
    try:
        return await service.get_buildings_geo(
            lat=params.lat,
            lon=params.lon,
            radius=params.radius,
            min_lat=params.min_lat,
            max_lat=params.max_lat,
            min_lon=params.min_lon,
            max_lon=params.max_lon,
            limit=limit,
            offset=offset,
        )
    except TwoFiltersException as ex:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=ex.message,
        )
    except BuildingNotGeoDataException as ex:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=ex.message
        )
    except (BuildingByRadiusNotFound, BuildingByBoxNotFound) as ex:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=ex.message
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
) -> PaginatedResponse[OrganizationResponse]:
    try:
        return await service.get_organizations_by_building(
            building_id=building_id,
            limit=limit,
            offset=offset,
        )
    except BuildingNotFoundException as ex:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=ex.message
        )
