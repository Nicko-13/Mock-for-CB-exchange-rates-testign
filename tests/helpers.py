import requests
from datetime import date

SERVICE_URL_TEMPLATE = 'http://0.0.0.0:{port}/{endpoint}'


def create_exchange_rates_api_call(
    target_date: date, xml_file: str, port: int = 8001
) -> tuple[int, dict]:
    """Создает новый документ и возвращает код ответа и тело ответа в виде словаря."""
    endpoint = 'create_exchange_rates'
    endpoint_url = SERVICE_URL_TEMPLATE.format(port=port, endpoint=endpoint)

    response = requests.post(
        url=endpoint_url,
        json={'target_date': target_date.strftime('%Y-%m-%d'), 'xml_file': xml_file},
    )

    return response.status_code, response.json()


def get_exchange_rates(target_date: date, port: int = 8001) -> tuple[int, dict]:
    """Возвращает статус ответа и ответ сервиса на указанную дату target_date."""
    endpoint = 'scripts/XML_daily.asp'
    endpoint_url = SERVICE_URL_TEMPLATE.format(port=port, endpoint=endpoint)

    response = requests.get(url=endpoint_url, params={'date_req': target_date})

    return response.status_code, response.json()


def delete_exchange_rates(target_date: date, port: int = 8001) -> tuple[int, dict]:
    """Удаляет запись о курсах валют на указанную дату target_dat и возвращает статус ответа."""
    endpoint = 'delete_exchange_rates'
    endpoint_url = SERVICE_URL_TEMPLATE.format(port=port, endpoint=endpoint)

    response = requests.delete(url=endpoint_url, params={'date_req': target_date})

    return response.status_code, response.json()


def check_status_code_and_response(
    expected_status_code: int,
    actual_status_code: int,
    expected_response: str | None = None,
    actual_response: str | None = None,
) -> None:
    """ "Проверяем, что статус код и содержание документа совпадают с ожидаемыми."""

    assert (
        expected_status_code == actual_status_code
    ), f'Актуальный статус код {actual_status_code} отличается от ожидаемого {expected_status_code}'

    assert (
        expected_response == actual_response
    ), f'Ожидаемый ответ: {expected_response} отличается от актуального: {actual_response}'
