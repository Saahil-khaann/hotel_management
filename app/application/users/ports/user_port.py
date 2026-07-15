from abc import ABC, abstractmethod


class UserPort(ABC):
    @abstractmethod
    async def get_user(self, user_id: str):
        ...
