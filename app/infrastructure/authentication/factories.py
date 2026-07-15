
from app.infrastructure.authentication.password_hasher import BcryptPasswordHasher
from app.infrastructure.authentication.jwt_service import JWTTokenService
from app.shared.config.settings import get_settings
from functools import lru_cache


class PasswordHasherFactory:
    @staticmethod
    @lru_cache()
    def create() -> BcryptPasswordHasher:
        return BcryptPasswordHasher()


class JWTServiceFactory:
    @staticmethod
    @lru_cache()
    def create() -> JWTTokenService:
        settings = get_settings()
        return JWTTokenService(settings)
