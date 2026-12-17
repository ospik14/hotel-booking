from datetime import datetime, timezone, timedelta
from core.db.uow import UnitOfWork
from apps.users.schemas import CurrentUser
from core.exceptions import BookingNotFoundError, InvalidBookingStatusError
from apps.bookings.models import BookingStatus
from .models import PaymentStatus
from .providers.monobank import MonobankClient

class PaymentService:
    def __init__(
            self, 
            uow: UnitOfWork, 
            mono_client: MonobankClient
    ):
        self.uow = uow
        self.mono_client = mono_client

    async def create_payment(self, booking_id: int, user: CurrentUser):
        async with self.uow as uow:
            booking = await uow.bookings.get_by_id(booking_id)

        if not booking or not booking.user_id == user.id:
            raise BookingNotFoundError()

        if booking.status == BookingStatus.PENDING_PAYMENT:
            raise InvalidBookingStatusError()

        async with self.uow as uow:
            payment = await uow.payments.get_by_booking_id(booking_id)

        if payment:
            return payment.checkout_url

        total_price = booking.total_price * 100

        async with self.uow as uow:
            payment = await uow.payments.create_payment(
                {
                    'user_id': user.id,
                    'booking_id': booking_id,
                    'amount': total_price,
                    'expires_at': datetime.now(timezone.utc) + timedelta(minutes=10),
                    'status': PaymentStatus.PENDING,     
                }
            )

        invoice = await self.mono_client.create_invoice(
            amount=total_price,
            reference=str(payment.id),
            #web_hook_url=None
        )

        async with self.uow as uow:
            await uow.payments.update_invoice(
                payment.id,
                invoice['invoiceId']
            )

        return {
            "payment_id": payment.id,
            "payment_url": invoice["pageUrl"]
        }

        
        