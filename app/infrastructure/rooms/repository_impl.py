from sqlalchemy import select, delete, update
from sqlalchemy.ext.asyncio import AsyncSession
from app.domain.rooms.models import Room as RoomEntity, RoomType as RoomTypeEntity, Amenity as AmenityEntity
from app.domain.rooms.repositories import RoomRepository
from app.domain.shared.value_objects import RoomNumber
from app.infrastructure.rooms.models import Room as RoomModel, RoomType as RoomTypeModel, Amenity as AmenityModel


def _map_amenity(model: AmenityModel) -> AmenityEntity:
    return AmenityEntity(id=str(model.id), name=model.name, icon=model.icon)


def _map_room_type(model: RoomTypeModel) -> RoomTypeEntity:
    return RoomTypeEntity(
        id=str(model.id),
        hotel_id=str(model.hotel_id),
        name=model.name,
        description=model.description,
        capacity=model.capacity,
        base_price=model.base_price,
    )


def _map_room(model: RoomModel) -> RoomEntity:
    return RoomEntity(
        id=str(model.id),
        hotel_id=str(model.hotel_id),
        room_type_id=str(model.room_type_id),
        room_number=RoomNumber(model.room_number),
        floor=model.floor,
        status=model.status,
        amenities=[_map_amenity(amenity) for amenity in model.amenities],
    )


class RoomRepositoryImpl(RoomRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(self, room: RoomEntity) -> RoomEntity:
        room_model = RoomModel(
            id=room.id,
            hotel_id=room.hotel_id,
            room_type_id=room.room_type_id,
            room_number=room.room_number.value,
            floor=room.floor,
            status=room.status,
        )
        self._session.add(room_model)
        await self._session.flush()
        await self._session.refresh(room_model)
        return _map_room(room_model)

    async def update(self, room: RoomEntity) -> RoomEntity:
        query = select(RoomModel).where(RoomModel.id == room.id)
        result = await self._session.execute(query)
        room_model = result.scalars().one_or_none()
        if room_model is None:
            raise ValueError("Room not found")

        room_model.room_type_id = room.room_type_id
        room_model.room_number = room.room_number.value
        room_model.floor = room.floor
        room_model.status = room.status
        await self._session.flush()
        await self._session.refresh(room_model)
        return _map_room(room_model)

    async def delete(self, room_id: str) -> None:
        await self._session.execute(delete(RoomModel).where(RoomModel.id == room_id))

    async def get_by_id(self, room_id: str) -> RoomEntity | None:
        query = select(RoomModel).where(RoomModel.id == room_id)
        result = await self._session.execute(query)
        room_model = result.scalars().one_or_none()
        return _map_room(room_model) if room_model else None

    async def list_rooms(self) -> list[RoomEntity]:
        query = select(RoomModel)
        result = await self._session.execute(query)
        rooms = result.scalars().all()
        return [_map_room(room) for room in rooms]

    async def get_by_hotel_and_room_number(self, hotel_id: str, room_number: str) -> RoomEntity | None:
        query = select(RoomModel).where(RoomModel.hotel_id == hotel_id, RoomModel.room_number == room_number)
        result = await self._session.execute(query)
        room_model = result.scalars().one_or_none()
        return _map_room(room_model) if room_model else None

    async def list_room_types(self, hotel_id: str) -> list[RoomTypeEntity]:
        query = select(RoomTypeModel).where(RoomTypeModel.hotel_id == hotel_id)
        result = await self._session.execute(query)
        return [_map_room_type(model) for model in result.scalars().all()]

    async def create_room_type(self, room_type: RoomTypeEntity) -> RoomTypeEntity:
        room_type_model = RoomTypeModel(
            id=room_type.id,
            hotel_id=room_type.hotel_id,
            name=room_type.name,
            description=room_type.description,
            capacity=room_type.capacity,
            base_price=room_type.base_price,
        )
        self._session.add(room_type_model)
        await self._session.flush()
        await self._session.refresh(room_type_model)
        return _map_room_type(room_type_model)

    async def list_amenities(self) -> list[AmenityEntity]:
        query = select(AmenityModel)
        result = await self._session.execute(query)
        return [_map_amenity(model) for model in result.scalars().all()]

    async def create_amenity(self, amenity: AmenityEntity) -> AmenityEntity:
        amenity_model = AmenityModel(id=amenity.id, name=amenity.name, icon=amenity.icon)
        self._session.add(amenity_model)
        await self._session.flush()
        await self._session.refresh(amenity_model)
        return _map_amenity(amenity_model)
