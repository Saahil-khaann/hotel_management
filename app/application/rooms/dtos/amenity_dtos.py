from pydantic import BaseModel, Field


class AmenityCreateRequest(BaseModel):
    name: str = Field(..., min_length=1)
    icon: str | None = None


class AmenityResponse(BaseModel):
    id: str
    name: str
    icon: str | None
