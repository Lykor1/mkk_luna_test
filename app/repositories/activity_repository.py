from typing import List, Tuple

from sqlalchemy import select, text, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload, aliased

from app.db.models import Activity, Organization


class ActivityRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_activity_by_id(self, activity_id: int) -> Activity | None:
        stmt = select(Activity).where(Activity.id == activity_id)
        result = await self.session.execute(stmt)

        return result.scalar_one_or_none()

    async def get_organizations_by_activity(
            self,
            activity_id: int,
            limit: int,
            offset: int,
    ) -> Tuple[List[Organization], int]:
        # cte_query = text(f"""
        #             WITH RECURSIVE activity_tree AS (
        #                 SELECT id, name, parent_id, level
        #                 FROM activities
        #                 WHERE id = :activity_id
        #                 UNION ALL
        #                 SELECT a.id, a.name, a.parent_id, a.level
        #                 FROM activities a
        #                 JOIN activity_tree at ON a.parent_id = at.id
        #                 WHERE a.level <= 3
        #             )
        #             SELECT id FROM activity_tree
        #         """)

        # result = await self.session.execute(cte_query, {'activity_id': activity_id})
        # activity_ids = [row[0] for row in result.fetchall()]

        activity_cte = (
            select(Activity)
            .where(Activity.id == activity_id)
            .cte(name="activity_tree", recursive=True)
        )

        activity_alias = aliased(Activity)
        activity_cte = activity_cte.union_all(
            select(activity_alias)
            .where(activity_alias.parent_id == activity_cte.c.id)
            .where(activity_alias.level <= 3)
        )

        stmt_ids = select(activity_cte.c.id)

        result_ids = await self.session.execute(stmt_ids)
        activity_ids = [row[0] for row in result_ids.fetchall()]

        if not activity_ids:
            return [], 0

        stmt = (
            select(Organization)
            .join(Organization.activities)
            .where(Activity.id.in_(activity_ids))
            .options(
                selectinload(Organization.phones),
                selectinload(Organization.activities)
            )
            .distinct()
            .limit(limit)
            .offset(offset)
        )

        organization_result = await self.session.execute(stmt)
        organizations = organization_result.scalars().all()

        count_stmt = (
            select(func.count(Organization.id.distinct()))
            .join(Organization.activities)
            .where(Activity.id.in_(activity_ids))
        )

        total_result = await self.session.execute(count_stmt)
        total = total_result.scalar_one()

        return organizations, total
