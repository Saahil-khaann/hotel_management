from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from app.domain.hotels.models import Hotel as HotelEntity, HotelAddress
from app.domain.hotels.repositories import HotelRepository
from app.infrastructure.hotels.models import Hotel as HotelModel
from app.domain.shared.value_objects import EmailAddress, PhoneNumber, Address
from app.domain.shared.enums import HotelStatus


def _map_address(model: HotelModel) -> HotelAddress:
    return HotelAddress(
        id=str(model.id),
        hotel_id=str(model.id),
        country=model.country,
        state=model.state,
        city=model.city,
        zip_code=model.zip_code,
        address=model.address,
    )


def _map_hotel(model: HotelModel) -> HotelEntity:
    return HotelEntity(
        id=str(model.id),
        name=model.name,
        email=EmailAddress(model.email),
        phone=PhoneNumber(model.phone),
        description=model.description,
        gst_number=model.gst_number,
        status=model.status,
        address=_map_address(model),
        created_at=model.created_at,
        updated_at=model.updated_at,
    )


class HotelRepositoryImpl(HotelRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(self, hotel: HotelEntity) -> HotelEntity:
        hotel_model = HotelModel(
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
        self._session.add(hotel_model)
        await self._session.flush()
        await self._session.refresh(hotel_model)
        return _map_hotel(hotel_model)

    async def update(self, hotel: HotelEntity) -> HotelEntity:
        query = select(HotelModel).where(HotelModel.id == hotel.id)
        result = await self._session.execute(query)
        hotel_model = result.scalars().one_or_none()
        if hotel_model is None:
            raise ValueError("Hotel not found")

        hotel_model.name = hotel.name
        hotel_model.email = hotel.email.value
        hotel_model.phone = hotel.phone.value
        hotel_model.description = hotel.description
        hotel_model.gst_number = hotel.gst_number
        hotel_model.status = hotel.status
        if hotel.address:
            hotel_model.country = hotel.address.country
            hotel_model.state = hotel.address.state
            hotel_model.city = hotel.address.city
            hotel_model.zip_code = hotel.address.zip_code
            hotel_model.address = hotel.address.address

        hotel_model.updated_at = hotel.updated_at
        await self._session.flush()
        await self._session.refresh(hotel_model)
        return _map_hotel(hotel_model)

    async def delete(self, hotel_id: str) -> None:
        await self._session.execute(delete(HotelModel).where(HotelModel.id == hotel_id))

    async def get_by_id(self, hotel_id: str) -> HotelEntity | None:
        query = select(HotelModel).where(HotelModel.id == hotel_id)
        result = await self._session.execute(query)
        hotel_model = result.scalars().one_or_none()
        return _map_hotel(hotel_model) if hotel_model else None

    async def list_hotels(self) -> list[HotelEntity]:
        query = select(HotelModel)
        result = await self._session.execute(query)
        hotel_models = result.scalars().all()
        return [_map_hotel(model) for model in hotel_models]

    async def get_by_email(self, email: str) -> HotelEntity | None:
        query = select(HotelModel).where(HotelModel.email == email)
        result = await self._session.execute(query)
        model = result.scalars().one_or_none()
        return _map_hotel(model) if model else None

    async def get_by_phone(self, phone: str) -> HotelEntity | None:
        query = select(HotelModel).where(HotelModel.phone == phone)
        result = await self._session.execute(query)
        model = result.scalars().one_or_none()
        return _map_hotel(model) if model else None
