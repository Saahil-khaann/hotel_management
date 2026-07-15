from app.domain.guests.repositories import GuestRepository


class GuestRepositoryImpl(GuestRepository):
    async def list_guests(self):
        raise NotImplementedError
