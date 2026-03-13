from typing import List

from pydantic import BaseModel

from app.schemas.activity import ActivityBase
from app.schemas.phone import PhoneBase


class OrganizationResponse(BaseModel):
    id: int
    name: str
    building_id: int
    phones: List[PhoneBase]
    activities: List[ActivityBase]

    class Config:
        from_attributes = True
