from typing import Any, Sequence
from sqlalchemy import text, select
from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession
from sqlalchemy.sql import Executable

from bot.database.engine import async_session
from bot.database.models import UserBase

from bot.schemas.database import UserDto

from bot.utils.common import gen_refname


class DatabaseRequests:
    def __init__(self, session_maker: async_sessionmaker[AsyncSession] = async_session):
        self.session_maker = session_maker

    async def add(self, instance: Any) -> None:
        async with self.session_maker() as session:
            async with session.begin():
                session.add(instance)

    async def add_all(self, instances: Sequence[Any]) -> None:
        async with self.session_maker() as session:
            async with session.begin():
                session.add_all(instances)

    async def select(self, query: Executable) -> Any:
        async with self.session_maker() as session:
            async with session.begin():
                result = await session.execute(query)
                return result.scalar_one_or_none()

    async def select_all(self, query: Executable) -> Sequence[Any]:
        async with self.session_maker() as session:
            async with session.begin():
                result = await session.execute(query)
                return result.all()

    async def update(self, query: Executable) -> None:
        async with self.session_maker() as session:
            async with session.begin():
                await session.execute(query)

    async def delete(self, query: Executable) -> None:
        async with self.session_maker() as session:
            async with session.begin():
                await session.execute(query)

    async def select_sql(self, raw_sql: str, params: dict | None = None) -> Sequence[Any]:
        async with self.session_maker() as session:
            async with session.begin():
                result = await session.execute(text(raw_sql), params or {})
                return result.all()

    async def execute_sql(self, raw_sql: str, params: dict | None = None) -> None:
        async with self.session_maker() as session:
            async with session.begin():
                await session.execute(text(raw_sql), params or {})


db_requests = DatabaseRequests()


class DatabaseTools:
    @staticmethod
    async def get_user(
        telegram_id: int | None = None,
        refname: str | None = None
    ) -> UserDto:
        if telegram_id == refname:
            return ValueError("You only need to pass one argument(telegram_id or refmame)")

        if telegram_id is not None:
            stmt = select(UserBase).where(UserBase.telegram_id == telegram_id)
        elif refname is not None:
            stmt = select(UserBase).where(UserBase.refname == refname)

        user = await db_requests.select(query=stmt)

        if user is None:
            return None

        return UserDto.model_validate(user)


    @staticmethod
    async def create_user(
        telegram_id: int,
        lang: str,
        referer: int = 0
    ) -> UserDto:
        user = await db_tools.get_user(telegram_id=telegram_id)

        if user is not None:
            return

        refname = gen_refname()
        new_user = UserBase(
            telegram_id=telegram_id,
            refname=refname,
            referer=referer,
            lang=lang
        )

        await db_requests.add(instance=new_user)

        return UserDto.model_validate(new_user)


db_tools = DatabaseTools()