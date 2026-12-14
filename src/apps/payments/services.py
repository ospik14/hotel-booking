from core.db.uow import UnitOfWork
from apps.users.schemas import CurrentUser
from core.exceptions import BookingNotFoundError, InvalidBookingStatusError
from apps.bookings.models import BookingStatus

class PaymentService:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    async def process_payment(self, booking_id: int, user: CurrentUser):
        async with self.uow as uow:
            booking = await uow.bookings.get_by_id(booking_id)

        if not booking or not booking.user_id == user.id:
            raise BookingNotFoundError()

        if booking.status == BookingStatus.PENDING_PAYMENT:
            raise InvalidBookingStatusError()