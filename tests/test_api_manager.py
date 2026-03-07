from unittest.mock import Mock, patch

import requests

from src.api_manager import get_hh_data


def test_get_hh_data_success() -> None:
    """Тест на успешное получение запроса"""
    fake_response = Mock()
    fake_response.status_code = 200
    fake_response.json.return_value = {
        "items": [
            {"id": 1, "name": "Python dev"},
            {"id": 2, "name": "Java dev"}
        ]
    }

    with patch("requests.get", return_value=fake_response):
        result = get_hh_data(1740, 1)
        print(result)

    assert result == [
        {"id": 1, "name": "Python dev"},
        {"id": 2, "name": "Java dev"}
    ]


def test_error_status_code() -> None:
    """Проверка статус кода"""
    fake_response = Mock()
    fake_response.status_code = 404
    with patch("requests.get", return_value=fake_response):
        result = get_hh_data(1740, 1)

    assert result is None


def test_error_request() -> None:
    """Проверка ошибки в запросе"""
    with patch('requests.get', side_effect=requests.exceptions.RequestException("Connection error")):
        result = get_hh_data(1740, 1)

        assert result is None  # Функция должна вернуть None


def test_error_json() -> None:
    """Проверка ошибки в запросе"""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.side_effect = ValueError("Invalid JSON")

    with patch('requests.get', return_value=mock_response):
        result = get_hh_data(1740, 1)

        assert result is None


def test_key_error() -> None:
    """Ошибка ключа items"""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "key_er": []
    }

    with patch('requests.get', return_value=mock_response):
        result = get_hh_data(1740, 1)

    assert result is None
