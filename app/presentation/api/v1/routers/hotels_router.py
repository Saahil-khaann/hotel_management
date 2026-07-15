from fastapi import APIRouter, Depends, status
from app.application.hotels.dtos.hotel_dtos import HotelCreateRequest, HotelResponse, HotelUpdateRequest
from app.application.hotels.services import HotelService
from app.infrastructure.hotels.repository import HotelRepositoryImpl
from app.shared.dependencies.database import get_db
from app.domain.hotels.repositories import HotelRepository

router = APIRouter(prefix="/hotels", tags=["Hotels"])


def get_hotel_service(db=Depends(get_db)) -> HotelService:
    hotel_repository: HotelRepository = HotelRepositoryImpl(db)
    return HotelService(hotel_repository)


@router.post("/", response_model=HotelResponse, status_code=status.HTTP_201_CREATED)
async def create_hotel(payload: HotelCreateRequest, service: HotelService = Depends(get_hotel_service)) -> HotelResponse:
    return await service.create_hotel(payload)


@router.get("/", response_model=list[HotelResponse])
async def list_hotels(service: HotelService = Depends(get_hotel_service)) -> list[HotelResponse]:
    return await service.list_hotels()


@router.get("/{hotel_id}", response_model=HotelResponse)
async def get_hotel(hotel_id: str, service: HotelService = Depends(get_hotel_service)) -> HotelResponse:
    return await service.get_hotel(hotel_id)


@router.put("/{hotel_id}", response_model=HotelResponse)
async def update_hotel(hotel_id: str, payload: HotelUpdateRequest, service: HotelService = Depends(get_hotel_service)) -> HotelResponse:
    return await service.update_hotel(hotel_id, payload)


@router.delete("/{hotel_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_hotel(hotel_id: str, service: HotelService = Depends(get_hotel_service)) -> None:
    await service.delete_hotel(hotel_id)
