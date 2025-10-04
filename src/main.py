from fastapi import FastAPI
from typing import Optional


app = FastAPI()


def create_exchange_rates():
    # Получает дату и название XML - файла
    # Подгружает файл и дату в базу, накладывает блокировку на работу с файлом.
    # Блокировка либо снимается сама через 2 минут, либо ее можно снять через функцию
    pass


@app.get("/scripts/XML_daily.asp")
def get_exchange_rates(date_req: Optional[str] = None):
    # Получает дату
    # Находит ХМL файл по дате
    # Снимает с него блокировку и возвращает пользователю
    if date_req is not None:
        return 'here is U XML, bro'
    return 'so far it\'s fine'


def delete_exchange_rates():
    # Получает дату
    # Находит XML файл по дате
    # Если на файл не наложена блокировка, удаляет его
    pass
