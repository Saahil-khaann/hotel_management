from abc import ABC, abstractmethod


class GuestRepository(ABC):
    @abstractmethod
    async def list_guests(self):
        ...
