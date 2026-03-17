from typing import Dict, Any

from app.exceptions import BuildingNotGeoDataException, BuildingByRadiusNotFound, BuildingByBoxNotFound, \
    TwoFiltersException
from app.repositories.building_repository import BuildingRepository


class BuildingService:

    def __init__(self, building_repository: BuildingRepository):
        self.building_repository = building_repository

    async def get_buildings_geo(
            self,
            lat: float | None,
            lon: float | None,
            radius: float | None,
            min_lat: float | None,
            max_lat: float | None,
            min_lon: float | None,
            max_lon: float | None,
            limit: int,
            offset: int,
    ) -> Dict[str, Any]:
        if None not in (lat, lon, radius):
            buildings, total = await self.building_repository.get_by_radius(
                lat,
                lon,
                radius,
                limit,
                offset
            )

            if not buildings:
                raise BuildingByRadiusNotFound(lat, lon, radius)

        elif None not in (min_lat, max_lat, min_lon, max_lon):
            buildings, total = await self.building_repository.get_by_bbox(
                min_lat,
                max_lat,
                min_lon,
                max_lon,
                limit,
                offset
            )

            if not buildings:
                raise BuildingByBoxNotFound(min_lat, max_lat, min_lon, max_lon)

        elif None not in (lat, lon, radius, min_lat, max_lat, min_lon, max_lon):
            raise TwoFiltersException()

        else:
            raise BuildingNotGeoDataException(lat, lon, radius, min_lat, max_lat, min_lon, max_lon)

        return {
            'total': total,
            'limit': limit,
            'offset': offset,
            'items': buildings,
        }
