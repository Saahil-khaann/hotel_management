from pydantic import BaseModel, Field


class RoomTypeCreateRequest(BaseModel):
    hotel_id: str = Field(...)
    name: str = Field(..., min_length=1)
    description: str | None = None
    capacity: int = Field(..., ge=0)
    base_price: float = Field(..., ge=0)


class RoomTypeResponse(BaseModel):
    id: str
    hotel_id: str
    name: str
    description: str | None
    capacity: int
    base_price: float
