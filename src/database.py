from sqlalchemy import PrimaryKeyConstraint
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncAttrs,
)
from sqlalchemy.orm import DeclarativeBase, declared_attr, Mapped, mapped_column
from sqlalchemy.types import LargeBinary
from src.config import get_db_url
from datetime import date
from typing import Annotated


DATABASE_URL = get_db_url()
engine = create_async_engine(DATABASE_URL)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)


def connection(method):
    async def wrapper(*args, **kwargs):
        async with async_session_maker() as session:
            try:
                return await method(*args, session=session, **kwargs)
            except Exception as e:
                await session.rollback()
                raise e
            finally:
                await session.close()

    return wrapper


target_date_annotation = Annotated[date, mapped_column(primary_key=True)]
xml_file_annotation = Annotated[bytes, mapped_column(nullable=False)]


class Base(AsyncAttrs, DeclarativeBase):
    __abstract__ = True

    type_annotation_map = {Annotated[LargeBinary, ...]: LargeBinary}

    @declared_attr.directive
    def __tablename__(cls) -> str:
        return f"{cls.__name__.lower()}s"


class ExchangeRateDB(Base):
    target_date: Mapped[target_date_annotation]
    xml_file: Mapped[xml_file_annotation]
