from abc import ABC, abstractmethod


class BookingPort(ABC):
    @abstractmethod
    async def create_booking(self, payload):
        ...
