
import pytest
from datetime import datetime, timedelta
from app.application.authentication.services import AuthenticationService
from app.domain.authentication.entities import User, RefreshToken, Role, Permission
from app.domain.authentication.services import PasswordHasher, TokenService
from app.domain.authentication.repositories import UserRepository, RefreshTokenRepository
from app.domain.authentication.exceptions import InvalidCredentials, UserAlreadyExists, UserNotFound
from app.shared.config.settings import Settings


class InMemoryUserRepository(UserRepository):
    def __init__(self):
        self.users = {}

    async def create(self, user: User) -> User:
        self.users[user.email] = user
        return user

    async def get_by_email(self, email: str) -> User | None:
        return self.users.get(email)

    async def get_by_id(self, user_id: str) -> User | None:
        return next((user for user in self.users.values() if user.id == user_id), None)

    async def update(self, user: User) -> User:
        self.users[user.email] = user
        return user

    async def delete(self, user_id: str) -> None:
        self.users = {k: v for k, v in self.users.items() if v.id != user_id}

    async def list_roles(self, user_id: str) -> list[Role]:
        user = await self.get_by_id(user_id)
        return user.roles if user else []


class InMemoryRefreshTokenRepository(RefreshTokenRepository):
    def __init__(self):
        self.tokens = {}

    async def create(self, refresh_token: RefreshToken) -> RefreshToken:
        # store by id, token_id and token_hash expected
        self.tokens[refresh_token.id] = refresh_token
        return refresh_token

    async def find_by_token(self, token: str) -> RefreshToken | None:
        # token format: token_id.secret
        try:
            token_id, _ = token.split('.', 1)
        except Exception:
            return None
        for token_data in self.tokens.values():
            if getattr(token_data, 'token_id', None) == token_id:
                import hashlib

                if hashlib.sha256(token.encode()).hexdigest() == token_data.token_hash:
                    return token_data
        return None

    async def revoke(self, refresh_token_id: str) -> None:
        if refresh_token_id in self.tokens:
            self.tokens[refresh_token_id].revoked_at = datetime.utcnow()

    async def revoke_all_for_user(self, user_id: str) -> None:
        for token in self.tokens.values():
            if token.user_id == user_id:
                token.revoked_at = datetime.utcnow()


class DummyHasher(PasswordHasher):
    async def hash_password(self, plain_text: str) -> str:
        return f"hashed-{plain_text}"

    async def verify_password(self, plain_text: str, hashed: str) -> bool:
        return hashed == f"hashed-{plain_text}"


class DummyTokenService(TokenService):
    def create_access_token(self, subject: str, roles: list[str]) -> str:
        return f"access-{subject}"

    def create_refresh_token(self, subject: str) -> str:
        return f"refresh-{subject}"

    def decode_access_token(self, token: str) -> dict:
        return {"sub": token.replace("access-", ""), "type": "access"}

    def decode_refresh_token(self, token: str) -> dict:
        # Not used in opaque token flow in tests; return mapping for compatibility
        return {"sub": token.replace("refresh-", ""), "type": "refresh"}


@pytest.fixture
def auth_service():
    user_repo = InMemoryUserRepository()
    refresh_repo = InMemoryRefreshTokenRepository()
    hasher = DummyHasher()
    token_service = DummyTokenService()
    settings = Settings(
        secret_key="test-secret",
        database_host="db",
        database_port=5432,
        database_user="user",
        database_password="pass",
        database_name="test",
        pgadmin_email="admin@example.com",
        pgadmin_password="admin",
    )
    return AuthenticationService(user_repo, refresh_repo, hasher, token_service, settings)


@pytest.mark.asyncio
async def test_register_creates_new_user(auth_service):
    user, tokens = await auth_service.register("jane@example.com", "jane", "password123")
    assert user.email == "jane@example.com"
    assert tokens.access_token == f"access-{user.id}"
    # refresh token should be opaque format token_id.secret
    assert isinstance(tokens.refresh_token, str) and "." in tokens.refresh_token


@pytest.mark.asyncio
async def test_register_duplicate_email_raises(auth_service):
    await auth_service.register("jane@example.com", "jane", "password123")
    with pytest.raises(UserAlreadyExists):
        await auth_service.register("jane@example.com", "jane2", "password123")


@pytest.mark.asyncio
async def test_login_success(auth_service):
    await auth_service.register("john@example.com", "john", "password123")
    user, tokens = await auth_service.login("john@example.com", "password123")
    assert user.email == "john@example.com"
    assert tokens.access_token == f"access-{user.id}"


@pytest.mark.asyncio
async def test_login_invalid_credentials(auth_service):
    with pytest.raises(InvalidCredentials):
        await auth_service.login("missing@example.com", "badpass")


@pytest.mark.asyncio
async def test_get_current_user_returns_user(auth_service):
    user, _ = await auth_service.register("alice@example.com", "alice", "password123")
    current_user = await auth_service.get_current_user(f"access-{user.id}")
    assert current_user.id == user.id
