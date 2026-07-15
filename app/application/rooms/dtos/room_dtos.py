from pydantic import BaseModel, Field
from app.domain.shared.enums import RoomStatus


class RoomCreateRequest(BaseModel):
    hotel_id: str = Field(...)
    room_type_id: str = Field(...)
    room_number: str = Field(..., min_length=1)
    floor: int = Field(..., ge=0)
    amenity_ids: list[str] = Field(default_factory=list)


class RoomUpdateRequest(BaseModel):
    room_type_id: str | None = None
    room_number: str | None = None
    floor: int | None = None
    status: RoomStatus | None = None
    amenity_ids: list[str] | None = None


class RoomResponse(BaseModel):
    id: str
    hotel_id: str
    room_type_id: str
    room_number: str
    floor: int
    status: RoomStatus
    amenity_ids: list[str]
