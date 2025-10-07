from datetime import datetime, timedelta
from tests import helpers
import allure

STATUS_CODE_OK = 200
STATUS_CODE_SERVER_ERROR = 500
FIRST_USER_PORT = 8001
SECOND_USER_PORT = 8002
THIRD_USER_PORT = 8003


def test_server_error_response():
    """
    Проверяем, что при попытке получить данные по дате больше текущей, сервис отдает ошибку 500.

    1. Запрашиваем курсы валют на завтрашнюю дату.
    2. Проверяем, что получена ошибка.
    """
    with allure.step('1. Запрашиваем курсы валют на завтрашнюю дату.'):
        tomorrow = datetime.today() + timedelta(days=1)
        status_code, response_dict = helpers.get_exchange_rates(tomorrow.date())

    with allure.step('2. Проверяем, что получена ошибка.'):
        helpers.check_status_code_and_response(
            expected_status_code=STATUS_CODE_SERVER_ERROR,
            actual_status_code=status_code,
            expected_response='Дата курсов валют не может быть равна или больше текущей.',
            actual_response=response_dict.get('message'),
        )


def test_idempotence_of_tests_data():
    """
    Проверяем, что тестовые данные будут оставаться идемпотентными для каждой тестовой сессии.

    1. Первый пользователь создает документ в базе данных.
    2. Второй пользователь создает документ в базе данных.
    3. Проверяем, что первый пользователь получил корректный документ.
    4. Проверяем, что второй пользователь получил корректный документ.
    5. Проверяем, что третий пользователь получил корректный документ.
    """
    yesterday = (datetime.today() - timedelta(days=1)).date()

    with allure.step('1. Первый пользователь создает документ в базе данных.'):
        first_user_xml_document = 'I am xml of the first user'
        status_code, _ = helpers.create_exchange_rates_api_call(
            target_date=yesterday,
            xml_file=first_user_xml_document,
            port=FIRST_USER_PORT,
        )
        helpers.check_status_code_and_response(
            expected_status_code=STATUS_CODE_OK, actual_status_code=status_code
        )

    with allure.step('2. Второй пользователь создает документ в базе данных.'):
        second_user_xml_document = 'I am xml of the second user'
        status_code, _ = helpers.create_exchange_rates_api_call(
            target_date=yesterday,
            xml_file=second_user_xml_document,
            port=SECOND_USER_PORT,
        )
        helpers.check_status_code_and_response(
            expected_status_code=STATUS_CODE_OK, actual_status_code=status_code
        )

    with allure.step(
        '3. Проверяем, что первый пользователь получил корректный документ.'
    ):
        status_code, first_user_received_xml = helpers.get_exchange_rates(
            target_date=yesterday, port=FIRST_USER_PORT
        )

        helpers.check_status_code_and_response(
            expected_status_code=STATUS_CODE_OK,
            actual_status_code=status_code,
            expected_response=first_user_xml_document,
            actual_response=first_user_received_xml.get('xml_file'),
        )

    with allure.step(
        '4. Проверяем, что второй пользователь получил корректный документ.'
    ):
        status_code, second_user_received_xml = helpers.get_exchange_rates(
            target_date=yesterday, port=SECOND_USER_PORT
        )

        helpers.check_status_code_and_response(
            expected_status_code=STATUS_CODE_OK,
            actual_status_code=status_code,
            expected_response=second_user_xml_document,
            actual_response=second_user_received_xml.get('xml_file'),
        )

    with allure.step(
        '5. Проверяем, что третий пользователь получил корректный документ.'
    ):
        status_code, third_user_received_xml = helpers.get_exchange_rates(
            target_date=yesterday, port=THIRD_USER_PORT
        )

        helpers.check_status_code_and_response(
            expected_status_code=STATUS_CODE_OK,
            actual_status_code=status_code,
            expected_response=second_user_xml_document,
            actual_response=third_user_received_xml.get('xml_file'),
        )
