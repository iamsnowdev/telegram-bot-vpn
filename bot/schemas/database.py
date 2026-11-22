from pydantic import BaseModel, ConfigDict


class UserDto(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    telegram_id: int
    refname: str
    referer: int
    lang: str