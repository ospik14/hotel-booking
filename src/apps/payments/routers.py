from fastapi import APIRouter
from apps.users.deps import current_user

router = APIRouter(
    prefix='/payments',
    tags=['payments']
)

@router.post('/{booging_id}/pay')
async def pay(service, booking_id: int, user: current_user):
    return