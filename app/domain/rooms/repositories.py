from abc import ABC, abstractmethod
from app.domain.rooms.models import Room, RoomType, Amenity


class RoomRepository(ABC):
    @abstractmethod
    async def create(self, room: Room) -> Room:
        ...

    @abstractmethod
    async def update(self, room: Room) -> Room:
        ...

    @abstractmethod
    async def delete(self, room_id: str) -> None:
        ...

    @abstractmethod
    async def get_by_id(self, room_id: str) -> Room | None:
        ...

    @abstractmethod
    async def list_rooms(self) -> list[Room]:
        ...

    @abstractmethod
    async def get_by_hotel_and_room_number(self, hotel_id: str, room_number: str) -> Room | None:
        ...

    @abstractmethod
    async def list_room_types(self, hotel_id: str) -> list[RoomType]:
        ...

    @abstractmethod
    async def create_room_type(self, room_type: RoomType) -> RoomType:
        ...

    @abstractmethod
    async def list_amenities(self) -> list[Amenity]:
        ...

    @abstractmethod
    async def create_amenity(self, amenity: Amenity) -> Amenity:
        ...
