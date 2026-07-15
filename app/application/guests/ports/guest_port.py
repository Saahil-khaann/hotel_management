from abc import ABC, abstractmethod


class GuestPort(ABC):
    @abstractmethod
    async def list_guests(self):
        ...
