from abc import ABC, abstractmethod


class HotelPort(ABC):
    @abstractmethod
    async def list_hotels(self):
        ...
