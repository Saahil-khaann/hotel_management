from abc import ABC, abstractmethod


class NotificationProvider(ABC):
    @abstractmethod
    async def notify(self, recipient: str, payload: dict) -> bool:
        ...
