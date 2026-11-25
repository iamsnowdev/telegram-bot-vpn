from sqlalchemy import select, insert

from bot.database.requests import db_requests
from bot.schemas.database import UserDto
from bot.database.models import UserBase

from bot.utils.common import gen_refname


async def get_user(
    telegram_id: int | None = None,
    refname: str | None = None
) -> UserDto:
    if telegram_id == refname:
        return ValueError("You only need to pass one argument(telegram_id or refmame)")

    if telegram_id is not None:
        stmt = select(UserBase).where(UserBase.telegram_id==telegram_id)
    elif refname is not None:
        stmt = select(UserBase).where(UserBase.refname==refname)

    user_data = await db_requests.select(stmt)

    if user_data is None:
        return None

    return UserDto.model_validate(user_data)


async def create_user(
    telegram_id: int,
    lang: str,
    referer: int = 0
) -> UserDto:
    user_data = await get_user(telegram_id=telegram_id)

    if user_data is not None:
        return UserDto.model_validate(user_data)

    refname = gen_refname()
    new_user = UserBase(
        telegram_id=telegram_id,
        refname=refname,
        referer=referer,
        lang=lang
    )

    await db_requests.add(new_user)

    return UserDto.model_validate(new_user)