
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime
from typing import List
from app.domain.shared.types import Identifier


@dataclass
class Permission:
    id: Identifier
    name: str
    description: str | None = None


@dataclass
class Role:
    id: Identifier
    name: str
    description: str | None = None
    permissions: List[Permission] = field(default_factory=list)


@dataclass
class User:
    id: Identifier
    email: str
    username: str
    hashed_password: str
    is_active: bool = True
    roles: List[Role] = field(default_factory=list)


@dataclass
class RefreshToken:
    id: Identifier
    token_id: str | None
    user_id: Identifier
    token_hash: str
    expires_at: datetime
    revoked_at: datetime | None = None
    created_at: datetime = field(default_factory=datetime.utcnow)

    @property
    def is_active(self) -> bool:
        return self.revoked_at is None and self.expires_at > datetime.utcnow()
