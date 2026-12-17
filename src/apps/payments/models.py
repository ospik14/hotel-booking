import enum
import uuid
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import DateTime, Enum, ForeignKey, String, BigInteger
from core.db.session import Base

class PaymentStatus(enum.Enum):
    PENDING = 'PENDING'
    PAID = 'PAID'
    FAILED = 'FAILED'

class Payment(Base):
    __tablename__='payments'
    
    public_id: Mapped[int] = mapped_column(primary_key=True)
    id: Mapped[uuid.UUID] = mapped_column(
        unique=True,
        index=True,
        default=uuid.uuid4
    )
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    booking_id: Mapped[int] = mapped_column(ForeignKey('bookings.id'))
    external_id: Mapped[int | None] = mapped_column(unique=True, nullable=True)
    amount: Mapped[int] = mapped_column(BigInteger, nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    status: Mapped[PaymentStatus] = mapped_column(
            Enum(
                PaymentStatus,
                name='bookingstatus',
                native_enum=True,
                values_callable=lambda enum_cls: [item.value for item in enum_cls],
            ),
            nullable=False,
        )
    checkout_url: Mapped[str | None] = mapped_column(unique=True, nullable=True) 
    
