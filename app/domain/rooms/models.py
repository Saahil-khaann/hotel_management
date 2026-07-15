from dataclasses import dataclass
from app.domain.shared.enums import RoomStatus
from app.domain.shared.value_objects import RoomNumber


@dataclass
class RoomType:
    id: str
    hotel_id: str
    name: str
    description: str | None
    capacity: int
    base_price: float


@dataclass
class Amenity:
    id: str
    name: str
    icon: str | None


@dataclass
class Room:
    id: str
    hotel_id: str
    room_type_id: str
    room_number: RoomNumber
    floor: int
    status: RoomStatus
    amenities: list[Amenity]
