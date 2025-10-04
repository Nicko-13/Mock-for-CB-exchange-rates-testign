from datetime import date, datetime

from pydantic import BaseModel, Field, field_validator


class ExchangeRates(BaseModel):
    """Описывает запись в базе данных о курсе валют на указанную дату."""

    target_date: date = Field(
        default=..., description='Дата, на которую опубликованы курсы валют'
    )
    xml_file: bytes = Field(
        default=..., description='Данные по курсам валют в формате XML'
    )

    @field_validator('target_date')
    @classmethod
    def validate_target_date(cls, target_date: date):
        if target_date and target_date >= datetime.now().date():
            raise ValueError('Дата публикации должна быть в прошлом')
        return target_date
