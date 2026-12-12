from core.db.uow import UnitOfWork
from .schemas import HotelCreate, HotelResponse
from apps.users.schemas import CurrentUser
from core.s3_client import upload_image_to_cloud
from core.exceptions import HotelNotExistsError

class HotelService:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    async def create_hotel(self, hotel_request: HotelCreate, user: CurrentUser):
        async with self.uow as uow:
            hotel = await uow.hotels.create_hotel(hotel_request, user.id)

        return HotelResponse.model_validate(hotel)

    async def upload_image(
        self, 
        file: bytes, 
        is_main_image: bool,
        filename: str, 
        hotel_id: int,
        user: CurrentUser
    ):
        async with self.uow as uow:
            hotel = await uow.hotels.get_by_id(hotel_id)

            if not hotel or not hotel.owner_id == user.id:
                raise HotelNotExistsError()
            if is_main_image:
                await uow.hotels.update_image(hotel_id)

            image_url = await upload_image_to_cloud(file, filename)
            await uow.hotels.create_image(image_url, hotel_id, is_main_image)

        return image_url

    async def get_hotels(self):
        async with self.uow as uow:
            hotels = await uow.hotels.get_list()

        return [HotelResponse.model_validate(hotel) for hotel in hotels]