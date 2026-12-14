import enum
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Enum, ForeignKey, String, BigInteger
from core.db.session import Base

class PaymentStatus(enum.Enum):
    PENDING = 'PENDING'
    PAID = 'PAID'
    FAILED = 'FAILED'

class Payment(Base):
    __tablename__='payments'
    
    public_id: Mapped[int] = mapped_column(primary_key=True)
    id: Mapped[int] = mapped_column(unique=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    booking_id: Mapped[int] = mapped_column(ForeignKey('bookings.id'))
    external_id: Mapped[int] = mapped_column(unique=True)
    amount: Mapped[int] = mapped_column(BigInteger, nullable=False)
    status: Mapped[PaymentStatus] = mapped_column(
            Enum(
                PaymentStatus,
                name='bookingstatus',
                native_enum=True,
                values_callable=lambda enum_cls: [item.value for item in enum_cls],
            ),
            nullable=False,
        )
    checkout_url: Mapped[str] 
    
