from abc import ABC, abstractmethod


class UserRepository(ABC):
    @abstractmethod
    async def get_by_id(self, user_id: str):
        ...
