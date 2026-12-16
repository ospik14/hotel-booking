from fastapi import Request, Depends
import httpx
from typing import Annotated
from .providers.monobank import MonobankClient
from core.config import MONOBANK_TOKEN
from .services import PaymentService
from core.global_deps import get_uow
from core.db.uow import UnitOfWork

def get_payment_service(
    uow: Annotated[UnitOfWork, Depends(get_uow)]
) -> PaymentService:
    return PaymentService(uow=uow)

payment_service = Annotated[PaymentService, Depends(get_payment_service)]

def get_http_client(request: Request):
    return request.state.http_client

def get_monobank_client(
        client: Annotated[httpx.AsyncClient, Depends(get_http_client)]
):
    return MonobankClient(
        http_client=client,
        token=MONOBANK_TOKEN
    )

monobank_client = Annotated[MonobankClient, Depends(get_monobank_client)]