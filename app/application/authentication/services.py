
from datetime import datetime, timedelta
from uuid import uuid4
from app.application.authentication.dtos.authentication_dtos import TokenResponse
from app.domain.authentication.entities import User, RefreshToken
from app.domain.authentication.exceptions import (
    InvalidCredentials,
    UserAlreadyExists,
    UserNotFound,
    InvalidToken,
)
from app.domain.authentication.repositories import (
    UserRepository,
    RefreshTokenRepository,
)
from app.domain.authentication.services import PasswordHasher, TokenService
from app.shared.config.settings import Settings
from app.shared.logging.logger import logger
import secrets
import hashlib


class AuthenticationService:
    def __init__(
        self,
        user_repository: UserRepository,
        refresh_token_repository: RefreshTokenRepository,
        password_hasher: PasswordHasher,
        token_service: TokenService,
        settings: Settings,
    ) -> None:
        self._user_repository = user_repository
        self._refresh_token_repository = refresh_token_repository
        self._password_hasher = password_hasher
        self._token_service = token_service
        self._settings = settings

    async def register(
        self,
        email: str,
        username: str,
        password: str,
    ) -> tuple[User, TokenResponse]:
        existing = await self._user_repository.get_by_email(email)
        if existing:
            logger.warning("Registration failed for email=%s because user exists", email)
            raise UserAlreadyExists("A user with that email already exists")

        hashed_password = await self._password_hasher.hash_password(password)
        user = User(
            id=str(uuid4()),
            email=email,
            username=username,
            hashed_password=hashed_password,
            is_active=True,
            roles=[],
        )
        created = await self._user_repository.create(user)
        access_token = self._token_service.create_access_token(created.id, [])
        # Issue opaque refresh token: token_id.secret
        token_id = uuid4().hex
        token_secret = secrets.token_urlsafe(32)
        refresh_token = f"{token_id}.{token_secret}"
        token_hash = hashlib.sha256(refresh_token.encode()).hexdigest()
        await self._refresh_token_repository.create(
            RefreshToken(
                id=str(uuid4()),
                token_id=token_id,
                user_id=created.id,
                token_hash=token_hash,
                expires_at=datetime.utcnow() + timedelta(days=self._settings.refresh_token_expire_days),
            )
        )
        logger.info("User registered email=%s id=%s", email, created.id)
        return created, TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            expires_in=self._settings.access_token_expire_minutes * 60,
        )

    async def login(self, email: str, password: str) -> tuple[User, TokenResponse]:
        user = await self._user_repository.get_by_email(email)
        if not user or not await self._password_hasher.verify_password(password, user.hashed_password):
            logger.warning("Login failed for email=%s", email)
            raise InvalidCredentials("Invalid email or password")

        access_token = self._token_service.create_access_token(user.id, [role.name for role in user.roles])
        # rotate refresh token
        token_id = uuid4().hex
        token_secret = secrets.token_urlsafe(32)
        refresh_token = f"{token_id}.{token_secret}"
        token_hash = hashlib.sha256(refresh_token.encode()).hexdigest()
        await self._refresh_token_repository.revoke_all_for_user(user.id)
        await self._refresh_token_repository.create(
            RefreshToken(
                id=str(uuid4()),
                token_id=token_id,
                user_id=user.id,
                token_hash=token_hash,
                expires_at=datetime.utcnow() + timedelta(days=self._settings.refresh_token_expire_days),
            )
        )
        logger.info("Login succeeded for email=%s id=%s", email, user.id)
        return user, TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            expires_in=self._settings.access_token_expire_minutes * 60,
        )

    async def refresh(self, refresh_token: str) -> TokenResponse:
        # opaque token: validate via repository which will verify SHA256 hash
        stored = await self._refresh_token_repository.find_by_token(refresh_token)
        if not stored or not stored.is_active:
            logger.warning("Refresh token invalid or expired")
            raise InvalidToken("Refresh token is invalid or expired")

        user = await self._user_repository.get_by_id(stored.user_id)
        if not user:
            logger.error("Refresh token owner not found user_id=%s", stored.user_id)
            raise UserNotFound("User not found")

        await self._refresh_token_repository.revoke(stored.id)
        access_token = self._token_service.create_access_token(user.id, [role.name for role in user.roles])
        token_id = uuid4().hex
        token_secret = secrets.token_urlsafe(32)
        new_refresh_token = f"{token_id}.{token_secret}"
        token_hash = hashlib.sha256(new_refresh_token.encode()).hexdigest()
        await self._refresh_token_repository.create(
            RefreshToken(
                id=str(uuid4()),
                token_id=token_id,
                user_id=user.id,
                token_hash=token_hash,
                expires_at=datetime.utcnow() + timedelta(days=self._settings.refresh_token_expire_days),
            )
        )
        logger.info("Refresh token issued for user_id=%s", user.id)
        return TokenResponse(
            access_token=access_token,
            refresh_token=new_refresh_token,
            expires_in=self._settings.access_token_expire_minutes * 60,
        )

    async def logout(self, refresh_token: str) -> None:
        stored = await self._refresh_token_repository.find_by_token(refresh_token)
        if stored:
            await self._refresh_token_repository.revoke(stored.id)
            logger.info("Refresh token revoked for user_id=%s", stored.user_id)

    async def get_current_user(self, access_token: str) -> User:
        payload = self._token_service.decode_access_token(access_token)
        user_id = payload.get("sub")
        if not user_id:
            raise InvalidToken("Access token is invalid")

        user = await self._user_repository.get_by_id(user_id)
        if not user:
            raise UserNotFound("User not found")

        return user
