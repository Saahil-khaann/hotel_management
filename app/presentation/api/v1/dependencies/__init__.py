from fastapi import Depends, HTTPException, Security, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from app.shared.dependencies.database import get_db
from app.shared.config.settings import get_settings
from app.infrastructure.authentication.repository import PostgresUserRepository, PostgresRefreshTokenRepository
from app.infrastructure.authentication.factories import PasswordHasherFactory, JWTServiceFactory
from app.application.authentication.services import AuthenticationService
from app.shared.logging.logger import logger
from app.domain.authentication.exceptions import Unauthorized, InvalidToken
from app.domain.authentication.entities import User

security = HTTPBearer()


def get_auth_service(db=Depends(get_db)) -> AuthenticationService:
	settings = get_settings()
	user_repository = PostgresUserRepository(db)
	refresh_token_repository = PostgresRefreshTokenRepository(db)
	password_hasher = PasswordHasherFactory.create()
	token_service = JWTServiceFactory.create()
	return AuthenticationService(
		user_repository,
		refresh_token_repository,
		password_hasher,
		token_service,
		settings,
	)


async def get_current_user(
	credentials: HTTPAuthorizationCredentials = Security(security),
	auth_service: AuthenticationService = Depends(get_auth_service),
) -> User:
	if not credentials.scheme.lower() == "bearer":
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication scheme")
	try:
		return await auth_service.get_current_user(credentials.credentials)
	except InvalidToken as exc:
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(exc))


def require_role(role_name: str):
	async def role_checker(current_user: User = Depends(get_current_user)) -> User:
		if role_name not in [role.name for role in current_user.roles]:
			raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient permissions")
		return current_user

	return role_checker
