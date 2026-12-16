from fastapi import APIRouter
from apps.users.deps import current_user
from .deps import payment_service, monobank_client

router = APIRouter(
    prefix='/payments',
    tags=['payments']
)

@router.post('/{booging_id}/pay')
async def pay(
    service: payment_service, 
    booking_id: int, 
    user: current_user,
    mono: monobank_client
):
    return