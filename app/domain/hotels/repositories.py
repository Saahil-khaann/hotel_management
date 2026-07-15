from abc import ABC, abstractmethod
from app.domain.hotels.models import Hotel


class HotelRepository(ABC):
    @abstractmethod
    async def create(self, hotel: Hotel) -> Hotel:
        ...

    @abstractmethod
    async def update(self, hotel: Hotel) -> Hotel:
        ...

    @abstractmethod
    async def delete(self, hotel_id: str) -> None:
        ...

    @abstractmethod
    async def get_by_id(self, hotel_id: str) -> Hotel | None:
        ...

    @abstractmethod
    async def list_hotels(self) -> list[Hotel]:
        ...

    @abstractmethod
    async def get_by_email(self, email: str) -> Hotel | None:
        ...

    @abstractmethod
    async def get_by_phone(self, phone: str) -> Hotel | None:
        ...
