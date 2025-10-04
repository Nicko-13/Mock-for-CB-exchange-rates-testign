import requests

SERVICE_URL = 'http://127.0.0.1:8000/scripts/XML_daily.asp'


def test_get_response_without_date():
    response = requests.get(SERVICE_URL)
    assert response.json() == 'so far it\'s fine'


def test_get_response_with_date():
    response = requests.get(url=SERVICE_URL, params={'date_req': '02/03/2021'})
    assert response.json() == 'here is U XML, bro'
