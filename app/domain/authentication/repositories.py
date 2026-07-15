
from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Iterable
from app.domain.authentication.entities import User, RefreshToken, Role, Permission


class UserRepository(ABC):
    @abstractmethod
    async def create(self, user: User) -> User:
        ...

    @abstractmethod
    async def get_by_email(self, email: str) -> User | None:
        ...

    @abstractmethod
    async def get_by_id(self, user_id: str) -> User | None:
        ...

    @abstractmethod
    async def update(self, user: User) -> User:
        ...

    @abstractmethod
    async def delete(self, user_id: str) -> None:
        ...

    @abstractmethod
    async def list_roles(self, user_id: str) -> list[Role]:
        ...


class RefreshTokenRepository(ABC):
    @abstractmethod
    async def create(self, refresh_token: RefreshToken) -> RefreshToken:
        ...

    @abstractmethod
    async def find_by_token(self, token: str) -> RefreshToken | None:
        ...

    @abstractmethod
    async def revoke(self, refresh_token_id: str) -> None:
        ...

    @abstractmethod
    async def revoke_all_for_user(self, user_id: str) -> None:
        ...


class RoleRepository(ABC):
    @abstractmethod
    async def get_by_name(self, name: str) -> Role | None:
        ...

    @abstractmethod
    async def get_by_id(self, role_id: str) -> Role | None:
        ...


class PermissionRepository(ABC):
    @abstractmethod
    async def get_by_name(self, name: str) -> Permission | None:
        ...

    @abstractmethod
    async def list_permissions(self) -> list[Permission]:
        ...
