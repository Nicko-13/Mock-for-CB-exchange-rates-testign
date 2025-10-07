import asyncio

import backoff
import psycopg2
from psycopg2 import OperationalError

from src.config import settings


@backoff.on_predicate(wait_gen=backoff.expo, max_time=120)
async def wait_for_postgres() -> bool:
    try:
        psycopg2.connect(
            dbname=settings.DB_NAME,
            user=settings.DB_USER,
            password=settings.DB_PASSWORD,
            host=settings.DB_HOST,
            port=settings.DB_PORT,
        )
        return True
    except OperationalError:
        return False


if __name__ == '__main__':
    asyncio.run(wait_for_postgres())
