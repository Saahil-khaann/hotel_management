from fastapi import APIRouter, Depends, status
from app.application.rooms.dtos.room_dtos import RoomCreateRequest, RoomResponse, RoomUpdateRequest
from app.application.rooms.dtos.room_type_dtos import RoomTypeCreateRequest, RoomTypeResponse
from app.application.rooms.dtos.amenity_dtos import AmenityCreateRequest, AmenityResponse
from app.application.rooms.services import RoomService
from app.infrastructure.rooms.repository import RoomRepositoryImpl
from app.shared.dependencies.database import get_db
from app.domain.rooms.repositories import RoomRepository

router = APIRouter(prefix="/rooms", tags=["Rooms"])


def get_room_service(db=Depends(get_db)) -> RoomService:
    room_repository: RoomRepository = RoomRepositoryImpl(db)
    return RoomService(room_repository)


@router.post("/", response_model=RoomResponse, status_code=status.HTTP_201_CREATED)
async def create_room(payload: RoomCreateRequest, service: RoomService = Depends(get_room_service)) -> RoomResponse:
    return await service.create_room(payload)


@router.get("/", response_model=list[RoomResponse])
async def list_rooms(service: RoomService = Depends(get_room_service)) -> list[RoomResponse]:
    return await service.list_rooms()


@router.get("/{room_id}", response_model=RoomResponse)
async def get_room(room_id: str, service: RoomService = Depends(get_room_service)) -> RoomResponse:
    return await service.get_room(room_id)


@router.put("/{room_id}", response_model=RoomResponse)
async def update_room(room_id: str, payload: RoomUpdateRequest, service: RoomService = Depends(get_room_service)) -> RoomResponse:
    return await service.update_room(room_id, payload)


@router.delete("/{room_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_room(room_id: str, service: RoomService = Depends(get_room_service)) -> None:
    await service.delete_room(room_id)


@router.post("/types", response_model=RoomTypeResponse, status_code=status.HTTP_201_CREATED)
async def create_room_type(payload: RoomTypeCreateRequest, service: RoomService = Depends(get_room_service)) -> RoomTypeResponse:
    return await service.create_room_type(payload)


@router.get("/types/{hotel_id}", response_model=list[RoomTypeResponse])
async def list_room_types(hotel_id: str, service: RoomService = Depends(get_room_service)) -> list[RoomTypeResponse]:
    return await service.list_room_types(hotel_id)


@router.post("/amenities", response_model=AmenityResponse, status_code=status.HTTP_201_CREATED)
async def create_amenity(payload: AmenityCreateRequest, service: RoomService = Depends(get_room_service)) -> AmenityResponse:
    return await service.create_amenity(payload)


@router.get("/amenities", response_model=list[AmenityResponse])
async def list_amenities(service: RoomService = Depends(get_room_service)) -> list[AmenityResponse]:
    return await service.list_amenities()
