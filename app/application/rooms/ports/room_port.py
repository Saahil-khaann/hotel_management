from abc import ABC, abstractmethod


class RoomPort(ABC):
    @abstractmethod
    async def list_rooms(self):
        ...
