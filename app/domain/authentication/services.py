
from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Protocol


class PasswordHasher(ABC):
    @abstractmethod
    async def hash_password(self, plain_text: str) -> str:
        ...

    @abstractmethod
    async def verify_password(self, plain_text: str, hashed: str) -> bool:
        ...


class TokenService(ABC):
    @abstractmethod
    def create_access_token(self, subject: str, roles: list[str]) -> str:
        ...

    @abstractmethod
    def create_refresh_token(self, subject: str) -> str:
        ...

    @abstractmethod
    def decode_access_token(self, token: str) -> dict:
        ...

    @abstractmethod
    def decode_refresh_token(self, token: str) -> dict:
        ...
