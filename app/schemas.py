from datetime import datetime
from pydantic import BaseModel, Field, field_validator


class AddressBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    street: str = Field(..., min_length=2, max_length=200)
    city: str = Field(..., min_length=2, max_length=100)
    state: str = Field(..., min_length=2, max_length=100)
    country: str = Field(..., min_length=2, max_length=100)
    postal_code: str = Field(..., min_length=3, max_length=20)

    latitude: float
    longitude: float

    @field_validator("latitude")
    @classmethod
    def validate_latitude(cls, value):
        if value < -90 or value > 90:
            raise ValueError("Latitude must be between -90 and 90")
        return value

    @field_validator("longitude")
    @classmethod
    def validate_longitude(cls, value):
        if value < -180 or value > 180:
            raise ValueError("Longitude must be between -180 and 180")
        return value


class AddressCreate(AddressBase):
    pass

class AddressUpdate(AddressBase):
    pass


class AddressResponse(AddressBase):
    id: int
    created_at: datetime

    model_config = {
        "from_attributes": True
    }