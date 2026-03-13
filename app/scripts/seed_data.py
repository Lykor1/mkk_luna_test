import asyncio
import random
from typing import List

from faker import Faker
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import *
from app.db.session import async_session_maker


class TestDataSeeder:
    ACTIVITY_TREE = [
        ('Еда', None, 0),

        ('Мясная продукция', 'Еда', 1),
        ('Молочная продукция', 'Еда', 1),

        ('Автомобили', None, 0),

        ('Легковые', 'Автомобили', 1),
        ('Запчасти', 'Легковые', 2),
        ('Аксессуары', 'Легковые', 2),

        ('Грузовые', 'Автомобили', 1),
        ('Запчасти', 'Грузовые', 2),
        ('Аксессуары', 'Грузовые', 2),
    ]

    def __init__(self, db: AsyncSession):
        self.db = db
        self.faker = Faker('ru_RU')

        self.activities = []
        self.activity_dict = {}
        self.buildings = []

    async def run(self):
        await self._truncate_tables()
        await self._create_buildings()
        await self._create_activities()
        await self._create_organizations()

        await self.db.commit()

        print(
            f'Добавлено:\n'
            f'{len(self.buildings)} зданий\n'
            f'{len(self.activities)} деятельностей\n'
            f'15 организаций'
        )

    async def _truncate_tables(self) -> None:
        print('Очистка старых данных')

        await self.db.execute(
            text(
                'TRUNCATE TABLE organization_activity, phones, organizations, buildings, activities RESTART IDENTITY CASCADE'
            )
        )
        await self.db.commit()

    async def _create_buildings(self, count: int = 5) -> None:
        for _ in range(count):
            building = Building(
                address=self.faker.address(),
                latitude=self.faker.latitude(),
                longitude=self.faker.longitude(),
            )
            self.db.add(building)
            self.buildings.append(building)

    async def _create_activities(self) -> None:
        for name, parent_name, level in self.ACTIVITY_TREE:
            parent = self.activity_dict.get(parent_name)

            activity = Activity(
                name=name,
                parent=parent,
                level=level,
            )
            self.db.add(activity)

            self.activities.append(activity)
            self.activity_dict[name] = activity

    async def _create_organizations(self, count: int = 15) -> None:
        roots = [act for act in self.activities if act.level == 0]

        for _ in range(count):
            organization = Organization(
                name=self.faker.company(),
                building=random.choice(self.buildings),
            )
            self.db.add(organization)

            activities = self._get_random_activity_path(random.choice(roots))
            organization.activities.extend(activities)

            self._add_phone(organization)

    def _add_phone(self, organization: Organization, count: int = 3) -> None:
        for _ in range(random.randint(1, count)):
            phone = Phone(
                phone_number=self.faker.phone_number(),
                organization=organization,
            )
            self.db.add(phone)

    def _get_random_activity_path(self, root: Activity, max_depth: int = 3) -> List[Activity]:
        path = [root]
        current = root

        while current.children and len(path) < max_depth:
            if random.random() < 0.5:
                break

            current = random.choice(current.children)
            path.append(current)

        return path


async def seed_test_data(db: AsyncSession) -> None:
    seeder = TestDataSeeder(db)
    await seeder.run()


async def main():
    async with async_session_maker() as db:
        await seed_test_data(db)


if __name__ == '__main__':
    asyncio.run(main())
