from pydantic import BaseModel, EmailStr, Field
from app.domain.shared.enums import HotelStatus


class HotelCreateRequest(BaseModel):
    name: str = Field(..., min_length=1)
    email: EmailStr
    phone: str = Field(..., min_length=6)
    description: str | None = None
    gst_number: str | None = None
    country: str = Field(..., min_length=1)
    state: str = Field(..., min_length=1)
    city: str = Field(..., min_length=1)
    zip_code: str = Field(..., min_length=1)
    address: str = Field(..., min_length=1)


class HotelUpdateRequest(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    phone: str | None = None
    description: str | None = None
    gst_number: str | None = None
    country: str | None = None
    state: str | None = None
    city: str | None = None
    zip_code: str | None = None
    address: str | None = None
    status: HotelStatus | None = None


class HotelResponse(BaseModel):
    id: str
    name: str
    email: EmailStr
    phone: str
    description: str | None
    gst_number: str | None
    status: HotelStatus
    country: str
    state: str
    city: str
    zip_code: str
    address: str
