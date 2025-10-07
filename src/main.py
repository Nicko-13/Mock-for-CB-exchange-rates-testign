from datetime import date, datetime

from fastapi import FastAPI
from fastapi.responses import JSONResponse

from src.models import ExchangeRates
from src import helpers


app = FastAPI()


@app.post(
    '/create_exchange_rates', summary='Создание записи в базе данных о курсах валют'
)
async def create_exchange_rates(exchange_rates: ExchangeRates):
    return await helpers.create_exchange_rates(exchange_rates)


@app.get('/scripts/XML_daily.asp', summary='Получаем курсы валют на заданную дату')
async def get_exchange_rates(date_req: date):
    if date_req >= datetime.now().date():
        return JSONResponse(
            status_code=500,
            content={
                "message": "Дата курсов валют не может быть равна или больше текущей."
            },
        )
    return await helpers.get_exchange_rates(date_req)


@app.delete('/delete_exchange_rates', summary='Удаляем курсы валют на заданную дату')
async def delete_exchange_rates(target_date: date):
    return await helpers.delete_exchange_rates(target_date)
