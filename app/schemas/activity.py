from pydantic import BaseModel


class ActivityBase(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True
