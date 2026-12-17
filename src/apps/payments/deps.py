from fastapi import Request, Depends
import httpx
from typing import Annotated
from .providers.monobank import MonobankClient
from core.config import MONOBANK_TOKEN
from .services import PaymentService
from core.global_deps import get_uow
from core.db.uow import UnitOfWork


def get_http_client(request: Request):
    return request.state.http_client

def get_monobank_client(
        client: Annotated[httpx.AsyncClient, Depends(get_http_client)]
):
    return MonobankClient(
        http_client=client,
        token=MONOBANK_TOKEN
    )

def get_payment_service(
    uow: Annotated[UnitOfWork, Depends(get_uow)],
    mono_client: Annotated[MonobankClient, Depends(get_monobank_client)]
) -> PaymentService:
    return PaymentService(
        uow=uow, 
        mono_client=mono_client
    )

payment_service = Annotated[PaymentService, Depends(get_payment_service)]
