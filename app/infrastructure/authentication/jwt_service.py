
from datetime import datetime, timedelta
from jose import JWTError, jwt
from app.domain.authentication.services import TokenService
from app.shared.config.settings import Settings
from app.domain.authentication.exceptions import InvalidToken, ExpiredToken


class JWTTokenService(TokenService):
    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    def create_access_token(self, subject: str, roles: list[str]) -> str:
        expires = datetime.utcnow() + timedelta(minutes=self._settings.access_token_expire_minutes)
        payload = {
            "sub": subject,
            "exp": expires,
            "type": "access",
            "roles": roles,
        }
        return jwt.encode(payload, self._settings.secret_key, algorithm=self._settings.jwt_algorithm)

    def create_refresh_token(self, subject: str) -> str:
        expires = datetime.utcnow() + timedelta(days=self._settings.refresh_token_expire_days)
        payload = {
            "sub": subject,
            "exp": expires,
            "type": "refresh",
        }
        return jwt.encode(payload, self._settings.secret_key, algorithm=self._settings.jwt_algorithm)

    def decode_access_token(self, token: str) -> dict:
        try:
            payload = jwt.decode(token, self._settings.secret_key, algorithms=[self._settings.jwt_algorithm])
        except JWTError as exc:
            raise InvalidToken("Access token is invalid") from exc
        if payload.get("type") != "access":
            raise InvalidToken("Token is not an access token")
        return payload

    def decode_refresh_token(self, token: str) -> dict:
        try:
            payload = jwt.decode(token, self._settings.secret_key, algorithms=[self._settings.jwt_algorithm])
        except JWTError as exc:
            raise InvalidToken("Refresh token is invalid") from exc
        if payload.get("type") != "refresh":
            raise InvalidToken("Token is not a refresh token")
        return payload
