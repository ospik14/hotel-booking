import httpx


class MonobankClient:
    BASE_URL = "https://api.monobank.ua"

    def __init__(
        self, 
        http_client: httpx.AsyncClient,
        token: str
    ):
        self.client = http_client
        self.token = token

    @property
    def headers(self):
        return {
            "X-Token": self.token
        }

    async def create_invoice(
        self,
        amount: int,
        reference: str,
       # web_hook_url: str
    ):
        response = await self.client.post(
            f"{self.BASE_URL}/api/merchant/invoice/create",
            headers=self.headers,
            json={
                "amount": amount,
                "ccy": 980,
                "merchantPaymInfo": {
                    "reference": reference
                },
                #"webHookUrl": web_hook_url
            }
        )

        response.raise_for_status()

        return response.json()

    async def get_invoice_status(
        self,
        invoice_id: str
    ):
        response = await self.client.get(
            f"{self.BASE_URL}/api/merchant/invoice/status",
            headers=self.headers,
            params={
                "invoiceId": invoice_id
            }
        )

        response.raise_for_status()

        return response.json()