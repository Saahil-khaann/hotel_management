
from fastapi import Request
from fastapi.responses import JSONResponse
from app.domain.authentication.exceptions import AuthenticationError


async def authentication_exception_handler(request: Request, exc: AuthenticationError) -> JSONResponse:
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)},
    )
