
from datetime import datetime
from typing import Optional
from sqlalchemy import select, delete, update
from sqlalchemy.ext.asyncio import AsyncSession
from app.domain.authentication.entities import User, RefreshToken, Role, Permission
from app.domain.authentication.repositories import UserRepository, RefreshTokenRepository, RoleRepository, PermissionRepository
from app.infrastructure.authentication.models import User as UserModel, Role as RoleModel, Permission as PermissionModel, RefreshToken as RefreshTokenModel
from app.infrastructure.authentication.models import user_roles, role_permissions
import hashlib


def _map_role(role_model: RoleModel) -> Role:
    return Role(
        id=str(role_model.id),
        name=role_model.name,
        description=role_model.description,
        permissions=[Permission(id=str(permission.id), name=permission.name, description=permission.description) for permission in role_model.permissions],
    )


def _map_user(user_model: UserModel) -> User:
    return User(
        id=str(user_model.id),
        email=user_model.email,
        username=user_model.username,
        hashed_password=user_model.hashed_password,
        is_active=user_model.is_active,
        roles=[_map_role(role) for role in user_model.roles],
    )


def _map_refresh_token(model: RefreshTokenModel) -> RefreshToken:
    return RefreshToken(
        id=str(model.id),
        user_id=str(model.user_id),
        token_hash=model.token_hash,
        expires_at=model.expires_at,
        revoked_at=model.revoked_at,
        created_at=model.created_at,
    )


class PostgresUserRepository(UserRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(self, user: User) -> User:
        user_model = UserModel(
            id=user.id,
            email=user.email,
            username=user.username,
            hashed_password=user.hashed_password,
            is_active=user.is_active,
        )
        self._session.add(user_model)
        await self._session.flush()
        await self._session.refresh(user_model)
        return _map_user(user_model)

    async def get_by_email(self, email: str) -> User | None:
        query = select(UserModel).where(UserModel.email == email)
        result = await self._session.execute(query)
        user_model = result.scalars().unique().one_or_none()
        return _map_user(user_model) if user_model else None

    async def get_by_id(self, user_id: str) -> User | None:
        query = select(UserModel).where(UserModel.id == user_id)
        result = await self._session.execute(query)
        user_model = result.scalars().unique().one_or_none()
        return _map_user(user_model) if user_model else None

    async def update(self, user: User) -> User:
        query = select(UserModel).where(UserModel.id == user.id)
        result = await self._session.execute(query)
        user_model = result.scalars().unique().one_or_none()
        if not user_model:
            raise ValueError("User not found")
        user_model.email = user.email
        user_model.username = user.username
        user_model.hashed_password = user.hashed_password
        user_model.is_active = user.is_active
        await self._session.flush()
        await self._session.refresh(user_model)
        return _map_user(user_model)

    async def delete(self, user_id: str) -> None:
        await self._session.execute(delete(UserModel).where(UserModel.id == user_id))

    async def list_roles(self, user_id: str) -> list[Role]:
        query = select(UserModel).where(UserModel.id == user_id)
        result = await self._session.execute(query)
        user_model = result.scalars().unique().one_or_none()
        return [_map_role(role) for role in user_model.roles] if user_model else []


class PostgresRefreshTokenRepository(RefreshTokenRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(self, refresh_token: RefreshToken) -> RefreshToken:
        token_model = RefreshTokenModel(
            id=refresh_token.id,
            user_id=refresh_token.user_id,
            token_id=refresh_token.token_id if hasattr(refresh_token, 'token_id') else None,
            token_hash=refresh_token.token_hash,
            expires_at=refresh_token.expires_at,
            revoked_at=refresh_token.revoked_at,
        )
        self._session.add(token_model)
        await self._session.flush()
        await self._session.refresh(token_model)
        return _map_refresh_token(token_model)

    async def find_by_token(self, token: str) -> RefreshToken | None:
        # Token format: "{token_id}.{secret}"
        try:
            token_id, _ = token.split('.', 1)
        except Exception:
            return None

        query = select(RefreshTokenModel).where(RefreshTokenModel.token_id == token_id, RefreshTokenModel.revoked_at.is_(None))
        result = await self._session.execute(query)
        token_model = result.scalars().unique().one_or_none()
        if not token_model:
            return None
        # Verify hash using SHA256
        hashed = hashlib.sha256(token.encode()).hexdigest()
        if hashed == token_model.token_hash:
            return _map_refresh_token(token_model)
        return None

    async def revoke(self, refresh_token_id: str) -> None:
        await self._session.execute(
            update(RefreshTokenModel)
            .where(RefreshTokenModel.id == refresh_token_id)
            .values(revoked_at=datetime.utcnow())
        )

    async def revoke_all_for_user(self, user_id: str) -> None:
        await self._session.execute(
            update(RefreshTokenModel)
            .where(RefreshTokenModel.user_id == user_id)
            .values(revoked_at=datetime.utcnow())
        )
