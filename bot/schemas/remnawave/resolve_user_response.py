from pydantic import BaseModel

from bot.schemas.pydantic.camel_model import CamelModel


class ResolveUser(CamelModel):
    id: int
    username: str
    short_uuid: str


class ResolveUserResponseDto(BaseModel):
    response: ResolveUser