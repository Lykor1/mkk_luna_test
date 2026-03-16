from pydantic import BaseModel, ConfigDict


class PhoneBase(BaseModel):
    phone_number: str

    model_config = ConfigDict(from_attributes=True)
