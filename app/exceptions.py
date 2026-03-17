from dataclasses import dataclass


@dataclass(eq=False)
class AppException(Exception):
    pass


@dataclass(eq=False)
class BuildingNotFoundException(AppException):
    id: int

    @property
    def message(self):
        return f'Здание с ID={self.id} не найдено'


@dataclass(eq=False)
class OrganizationNotFoundException(AppException):
    id: int

    @property
    def message(self):
        return f'Организация с ID={self.id} не найдена'


@dataclass(eq=False)
class OrganizationByNameNotFoundException(AppException):
    name: str

    @property
    def message(self):
        return f'Организация по имени "{self.name}" не найдена'


@dataclass(eq=False)
class ActivityNotFoundException(AppException):
    id: int

    @property
    def message(self):
        return f'Деятельность с ID={self.id} не найдена'


@dataclass(eq=False)
class BuildingNotGeoDataException(AppException):
    lat: float | None
    lon: float | None
    radius: float | None
    min_lat: float | None
    max_lat: float | None
    min_lon: float | None
    max_lon: float | None

    @property
    def message(self):
        return (
            f'Необходимо ввести:\n'
            f'lat, lon, radius ({self.lat}, {self.lon}, {self.radius})\n'
            f'или min_lat, max_lat, min_lon, max_lon ({self.min_lat}, {self.max_lat}, {self.min_lon}, {self.max_lon})'
        )


@dataclass(eq=False)
class BuildingByRadiusNotFound(AppException):
    lat: float
    lon: float
    radius: float

    @property
    def message(self):
        return f'Зданий в окружности с центром ({self.lat, self.lon}) и радиусом={self.radius} не найдено'


@dataclass(eq=False)
class BuildingByBoxNotFound(AppException):
    min_lat: float
    max_lat: float
    min_lon: float
    max_lon: float

    @property
    def message(self):
        return f'Зданий в области с начальными ({self.min_lat}, {self.min_lon}) и конечными координатами ({self.max_lat}, {self.max_lon}) не найдено'


@dataclass(eq=False)
class TwoFiltersException(AppException):

    @property
    def message(self):
        return 'Нельзя использовать оба фильтра одновременно'
