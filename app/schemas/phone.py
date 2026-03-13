from pydantic import BaseModel


class PhoneBase(BaseModel):
    phone_number: str

    class Config:
        from_attributes = True
