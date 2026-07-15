from abc import ABC, abstractmethod


class AuthenticationPort(ABC):
    @abstractmethod
    async def authenticate(self, username: str, password: str) -> bool:
        ...
