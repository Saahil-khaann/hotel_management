from abc import ABC, abstractmethod


class NotificationPort(ABC):
    @abstractmethod
    async def send(self, recipient: str, message: str):
        ...
