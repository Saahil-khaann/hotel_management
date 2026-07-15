from abc import ABC, abstractmethod


class BookingRepository(ABC):
    @abstractmethod
    async def create_booking(self, booking_data):
        ...
