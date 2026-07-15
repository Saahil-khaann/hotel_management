from dataclasses import dataclass
from datetime import datetime
from app.domain.shared.enums import HotelStatus
from app.domain.shared.value_objects import EmailAddress, PhoneNumber


@dataclass
class HotelAddress:
    id: str
    hotel_id: str
    country: str
    state: str
    city: str
    zip_code: str
    address: str


@dataclass
class Hotel:
    id: str
    name: str
    email: EmailAddress
    phone: PhoneNumber
    description: str | None
    gst_number: str | None
    status: HotelStatus
    address: HotelAddress | None
    created_at: datetime
    updated_at: datetime
