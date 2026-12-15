from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_, insert
from .models import Payment, PaymentStatus

class PaymentRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_booking_id(self, booking_id: int):
        stmt = (
            select(Payment)
            .where(Payment.booking_id == booking_id)
            .where(
                or_(
                    Payment.status == PaymentStatus.PAID,
                    Payment.status == PaymentStatus.PENDING
                )
            )
        )
        result = await self.session.execute(stmt)

        return result.scalars().first()

    async def create_payment(self, data: dict):
        stmt = (
            insert(Payment)
            .values(**data)
        )
        await self.session.execute(stmt)