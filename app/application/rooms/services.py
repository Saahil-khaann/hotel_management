import uuid
from datetime import datetime
from typing import List
from app.application.rooms.dtos.amenity_dtos import AmenityCreateRequest, AmenityResponse
from app.application.rooms.dtos.room_dtos import RoomCreateRequest, RoomResponse, RoomUpdateRequest
from app.application.rooms.dtos.room_type_dtos import RoomTypeCreateRequest, RoomTypeResponse
from app.domain.rooms.models import Room as RoomEntity, RoomType as RoomTypeEntity, Amenity as AmenityEntity
from app.domain.rooms.repositories import RoomRepository
from app.domain.shared.enums import RoomStatus
from app.domain.shared.value_objects import RoomNumber


class RoomService:
    def __init__(self, room_repository: RoomRepository) -> None:
        self._room_repository = room_repository

    async def create_room(self, payload: RoomCreateRequest) -> RoomResponse:
        room = RoomEntity(
            id=str(uuid.uuid4()),
            hotel_id=payload.hotel_id,
            room_type_id=payload.room_type_id,
            room_number=RoomNumber(payload.room_number),
            floor=payload.floor,
            status=RoomStatus.AVAILABLE,
            amenities=[AmenityEntity(id=amenity_id, name="", icon=None) for amenity_id in payload.amenity_ids],
        )
        created = await self._room_repository.create(room)
        return self._to_response(created)

    async def update_room(self, room_id: str, payload: RoomUpdateRequest) -> RoomResponse:
        existing = await self._room_repository.get_by_id(room_id)
        if not existing:
            raise ValueError("Room not found")

        updated = RoomEntity(
            id=existing.id,
            hotel_id=existing.hotel_id,
            room_type_id=payload.room_type_id or existing.room_type_id,
            room_number=RoomNumber(payload.room_number) if payload.room_number else existing.room_number,
            floor=payload.floor if payload.floor is not None else existing.floor,
            status=payload.status if payload.status is not None else existing.status,
            amenities=[AmenityEntity(id=amenity_id, name="", icon=None) for amenity_id in (payload.amenity_ids or [a.id for a in existing.amenities])],
        )
        updated = await self._room_repository.update(updated)
        return self._to_response(updated)

    async def delete_room(self, room_id: str) -> None:
        await self._room_repository.delete(room_id)

    async def get_room(self, room_id: str) -> RoomResponse:
        room = await self._room_repository.get_by_id(room_id)
        if not room:
            raise ValueError("Room not found")
        return self._to_response(room)

    async def list_rooms(self) -> list[RoomResponse]:
        rooms = await self._room_repository.list_rooms()
        return [self._to_response(room) for room in rooms]

    async def create_room_type(self, payload: RoomTypeCreateRequest) -> RoomTypeResponse:
        room_type = RoomTypeEntity(
            id=str(uuid.uuid4()),
            hotel_id=payload.hotel_id,
            name=payload.name,
            description=payload.description,
            capacity=payload.capacity,
            base_price=payload.base_price,
        )
        created = await self._room_repository.create_room_type(room_type)
        return RoomTypeResponse(
            id=created.id,
            hotel_id=created.hotel_id,
            name=created.name,
            description=created.description,
            capacity=created.capacity,
            base_price=created.base_price,
        )

    async def list_room_types(self, hotel_id: str) -> list[RoomTypeResponse]:
        types = await self._room_repository.list_room_types(hotel_id)
        return [RoomTypeResponse(
            id=room_type.id,
            hotel_id=room_type.hotel_id,
            name=room_type.name,
            description=room_type.description,
            capacity=room_type.capacity,
            base_price=room_type.base_price,
        ) for room_type in types]

    async def create_amenity(self, payload: AmenityCreateRequest) -> AmenityResponse:
        amenity = AmenityEntity(id=str(uuid.uuid4()), name=payload.name, icon=payload.icon)
        created = await self._room_repository.create_amenity(amenity)
        return AmenityResponse(id=created.id, name=created.name, icon=created.icon)

    async def list_amenities(self) -> list[AmenityResponse]:
        amenities = await self._room_repository.list_amenities()
        return [AmenityResponse(id=amenity.id, name=amenity.name, icon=amenity.icon) for amenity in amenities]

    def _to_response(self, room: RoomEntity) -> RoomResponse:
        return RoomResponse(
            id=room.id,
            hotel_id=room.hotel_id,
            room_type_id=room.room_type_id,
            room_number=room.room_number.value,
            floor=room.floor,
            status=room.status,
            amenity_ids=[amenity.id for amenity in room.amenities],
        )
