from typing import List

from pydantic import BaseModel, ConfigDict

from app.schemas.organization import OrganizationResponse


class BuildingWithOrganizationsResponse(BaseModel):
    id: int
    address: str
    latitude: float
    longitude: float
    organizations: List[OrganizationResponse]

    model_config = ConfigDict(from_attributes=True)


class GetBuildingsGeoParams(BaseModel):
    lat: float | None = None
    lon: float | None = None
    radius: float | None = None
    min_lat: float | None = None
    max_lat: float | None = None
    min_lon: float | None = None
    max_lon: float | None = None

    model_config = ConfigDict(extra='forbid')
