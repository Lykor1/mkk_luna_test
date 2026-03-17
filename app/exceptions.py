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
