from sqlalchemy import BigInteger
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import AsyncAttrs

from bot.database.engine import engine


class Base(AsyncAttrs, DeclarativeBase):
     def __repr__(self) -> str:
        cols = [f"{col}={getattr(self, col)!r}" for col in self.__table__.columns.keys()]

        return f"{self.__class__.__name__}({', '.join(cols)})"


class UserBase(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    telegram_id: Mapped[int] = mapped_column(BigInteger, unique=True, nullable=False)
    refname: Mapped[str] = mapped_column(unique=True, nullable=False)
    referer: Mapped[int] = mapped_column(BigInteger, nullable=False, server_default="0")
    lang: Mapped[str] = mapped_column(nullable=False, server_default="ru")
    


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)