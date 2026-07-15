
from fastapi import APIRouter
from app.presentation.api.v1.routers.authentication_router import router as auth_router
from app.presentation.api.v1.routers.hotels_router import router as hotels_router
from app.presentation.api.v1.routers.rooms_router import router as rooms_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(auth_router)
api_router.include_router(hotels_router)
api_router.include_router(rooms_router)
