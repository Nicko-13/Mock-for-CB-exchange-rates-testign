from datetime import date

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.dialects.postgresql import insert

from src.database import ExchangeRateDB, connection
from src.models import ExchangeRates
from src.cache import session_cache


@connection
async def create_exchange_rates(exchange_rates: ExchangeRates, session: AsyncSession):
    update_statement = (
        insert(ExchangeRateDB)
        .values(**exchange_rates.dict())
        .on_conflict_do_update(
            constraint='exchangeratedbs_pkey', set_=exchange_rates.dict()
        )
    )

    await session.execute(update_statement)
    session_cache.put(exchange_rates.target_date, exchange_rates)

    try:
        await session.commit()
    except SQLAlchemyError as e:
        await session.rollback()
        raise e
    return exchange_rates


@connection
async def get_exchange_rates(date_req: date, session: AsyncSession):
    if date_req in session_cache:
        return session_cache.get(date_req)

    query = select(ExchangeRateDB).filter_by(target_date=date_req).with_for_update()
    result = await session.execute(query)
    result = result.scalar_one_or_none()

    await session.commit()

    if result is None:
        return {'message': f'Курсы валют на дату {date_req} отсутствуют в моках.'}
    return result


@connection
async def delete_exchange_rates(target_date: date, session: AsyncSession):
    if target_date in session_cache:
        session_cache.delete(target_date)

    exchange_rates_to_delete = await session.get(ExchangeRateDB, target_date)
    if exchange_rates_to_delete:
        await session.delete(exchange_rates_to_delete)

    try:
        await session.commit()
    except SQLAlchemyError as e:
        await session.rollback()
        raise e
