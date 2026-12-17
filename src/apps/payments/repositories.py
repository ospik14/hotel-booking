import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_, insert, update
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
            .returning(Payment)
        )
        result = await self.session.execute(stmt)

        return result.scalar_one()

    async def update_invoice(
        self, 
        payment_id: uuid.UUID,
        external_id: str
    ):
        stmt = (
            update(Payment)
            .where(Payment.id == payment_id)
            .values(external_id=external_id)
        )

        await self.session.execute(stmt)