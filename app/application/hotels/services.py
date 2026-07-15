import uuid
from datetime import datetime
from typing import Optional
from app.application.hotels.dtos.hotel_dtos import HotelCreateRequest, HotelResponse, HotelUpdateRequest
from app.domain.hotels.models import Hotel as HotelEntity, HotelAddress
from app.domain.hotels.repositories import HotelRepository
from app.domain.shared.enums import HotelStatus
from app.domain.shared.value_objects import Address, EmailAddress, PhoneNumber


class HotelService:
    def __init__(self, hotel_repository: HotelRepository) -> None:
        self._hotel_repository = hotel_repository

    async def create_hotel(self, payload: HotelCreateRequest) -> HotelResponse:
        hotel_entity = HotelEntity(
            id=str(uuid.uuid4()),
            name=payload.name,
            email=EmailAddress(payload.email),
            phone=PhoneNumber(payload.phone),
            description=payload.description,
            gst_number=payload.gst_number,
            status=HotelStatus.ACTIVE,
            address=HotelAddress(
                id=str(uuid.uuid4()),
                hotel_id="",
                country=payload.country,
                state=payload.state,
                city=payload.city,
                zip_code=payload.zip_code,
                address=payload.address,
            ),
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )
        hotel_entity.address.hotel_id = hotel_entity.id
        created = await self._hotel_repository.create(hotel_entity)
        return self._to_response(created)

    async def update_hotel(self, hotel_id: str, payload: HotelUpdateRequest) -> HotelResponse:
        existing = await self._hotel_repository.get_by_id(hotel_id)
        if not existing:
            raise ValueError("Hotel not found")

        updated_address = None
        if existing.address:
            updated_address = HotelAddress(
                id=existing.address.id,
                hotel_id=existing.address.hotel_id,
                country=payload.country or existing.address.country,
                state=payload.state or existing.address.state,
                city=payload.city or existing.address.city,
                zip_code=payload.zip_code or existing.address.zip_code,
                address=payload.address or existing.address.address,
            )

        updated = HotelEntity(
            id=existing.id,
            name=payload.name or existing.name,
            email=EmailAddress(payload.email) if payload.email else existing.email,
            phone=PhoneNumber(payload.phone) if payload.phone else existing.phone,
            description=payload.description if payload.description is not None else existing.description,
            gst_number=payload.gst_number if payload.gst_number is not None else existing.gst_number,
            status=payload.status if payload.status is not None else existing.status,
            address=updated_address,
            created_at=existing.created_at,
            updated_at=datetime.utcnow(),
        )
        updated = await self._hotel_repository.update(updated)
        return self._to_response(updated)

    async def delete_hotel(self, hotel_id: str) -> None:
        await self._hotel_repository.delete(hotel_id)

    async def get_hotel(self, hotel_id: str) -> HotelResponse:
        hotel = await self._hotel_repository.get_by_id(hotel_id)
        if not hotel:
            raise ValueError("Hotel not found")
        return self._to_response(hotel)

    async def list_hotels(self) -> list[HotelResponse]:
        hotels = await self._hotel_repository.list_hotels()
        return [self._to_response(hotel) for hotel in hotels]

    def _to_response(self, hotel: HotelEntity) -> HotelResponse:
        return HotelResponse(
            id=hotel.id,
            name=hotel.name,
            email=hotel.email.value,
            phone=hotel.phone.value,
            description=hotel.description,
            gst_number=hotel.gst_number,
            status=hotel.status,
            country=hotel.address.country if hotel.address else "",
            state=hotel.address.state if hotel.address else "",
            city=hotel.address.city if hotel.address else "",
            zip_code=hotel.address.zip_code if hotel.address else "",
            address=hotel.address.address if hotel.address else "",
        )
