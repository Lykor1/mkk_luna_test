from fastapi import APIRouter, Depends

from app.api.dependencies import get_organization_service
from app.core.security import get_api_key
from app.schemas.organization import OrganizationResponse
from app.services.organization_service import OrganizationService

router = APIRouter(
    prefix="/organizations",
    tags=["organizations"]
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
    return await service.get_by_id(organization_id=organization_id)
