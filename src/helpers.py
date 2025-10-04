from datetime import date

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import ExchangeRateDB, connection
from src.models import ExchangeRates


@connection
async def create_exchange_rates(exchange_rates: ExchangeRates, session: AsyncSession):
    new_instance = ExchangeRateDB(**exchange_rates.dict())
    session.add(new_instance)

    try:
        await session.commit()
    except SQLAlchemyError as e:
        await session.rollback()
        raise e
    return new_instance


@connection
async def get_exchange_rates(date_req: date, session: AsyncSession):
    query = select(ExchangeRateDB).filter_by(target_date=date_req).with_for_update()
    result = await session.execute(query)
    result = result.scalar_one_or_none()

    await session.commit()

    if result is None:
        return {'message': f'Курсы валют на дату {date_req} отсутствуют в моках.'}
    return result


@connection
async def delete_exchange_rates(target_date: date, session: AsyncSession):
    exchange_rates_to_delete = await session.get(ExchangeRateDB, target_date)
    if exchange_rates_to_delete:
        await session.delete(exchange_rates_to_delete)

    try:
        await session.commit()
    except SQLAlchemyError as e:
        await session.rollback()
        raise e
