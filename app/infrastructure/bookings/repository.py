from app.domain.bookings.repositories import BookingRepository


class BookingRepositoryImpl(BookingRepository):
    async def create_booking(self, booking_data):
        raise NotImplementedError
