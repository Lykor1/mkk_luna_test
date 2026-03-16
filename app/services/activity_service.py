from typing import Dict, Any

from fastapi import HTTPException, status

from app.repositories.activity_repository import ActivityRepository


class ActivityService:

    def __init__(self, activity_repository: ActivityRepository):
        self.activity_repository = activity_repository

    async def get_organizations_by_activity(
            self,
            activity_id: int,
            limit: int,
            offset: int
    ) -> Dict[str, Any]:
        activity = await self.activity_repository.get_activity_by_id(activity_id)

        if not activity:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f'Деятельность с ID={activity_id} не найдена'
            )

        organizations, total = await self.activity_repository.get_organizations_by_activity(activity_id, limit, offset)

        return {
            'total': total,
            'limit': limit,
            'offset': offset,
            'items': organizations,
        }
