
from fastapi import APIRouter, Depends, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from app.application.authentication.dtos.authentication_dtos import (
    RegisterRequest,
    LoginRequest,
    RefreshRequest,
    LogoutRequest,
    UserResponse,
    TokenResponse,
)
from app.presentation.api.v1.dependencies import (
    get_auth_service,
    get_current_user,
    require_role,
)
from app.domain.authentication.entities import User

router = APIRouter(prefix="/auth", tags=["Authentication"])
security = HTTPBearer()


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(
    payload: RegisterRequest,
    auth_service = Depends(get_auth_service),
) -> TokenResponse:
    _, tokens = await auth_service.register(payload.email, payload.username, payload.password)
    return tokens


@router.post("/login", response_model=TokenResponse)
async def login(
    payload: LoginRequest,
    auth_service = Depends(get_auth_service),
) -> TokenResponse:
    _, tokens = await auth_service.login(payload.email, payload.password)
    return tokens


@router.post("/refresh", response_model=TokenResponse)
async def refresh(
    payload: RefreshRequest,
    auth_service = Depends(get_auth_service),
) -> TokenResponse:
    return await auth_service.refresh(payload.refresh_token)


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(
    payload: LogoutRequest,
    auth_service = Depends(get_auth_service),
) -> None:
    await auth_service.logout(payload.refresh_token)


@router.get("/me", response_model=UserResponse)
async def me(
    current_user: User = Depends(get_current_user),
) -> UserResponse:
    return UserResponse(
        id=current_user.id,
        email=current_user.email,
        username=current_user.username,
        is_active=current_user.is_active,
        roles=[role.name for role in current_user.roles],
        created_at=current_user.created_at if hasattr(current_user, 'created_at') else None,
    )


@router.get("/admin", response_model=UserResponse)
async def admin_area(
    current_user: User = Depends(require_role("admin")),
) -> UserResponse:
    return UserResponse(
        id=current_user.id,
        email=current_user.email,
        username=current_user.username,
        is_active=current_user.is_active,
        roles=[role.name for role in current_user.roles],
        created_at=current_user.created_at if hasattr(current_user, 'created_at') else None,
    )
