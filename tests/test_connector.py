from unittest.mock import patch
from src.connector import api_connection
import requests


def test_api_connection():
    with patch("src.connector.requests.get") as fake_get:
        fake_get.return_value.status_code = 404
        result = api_connection("https://example.com", 5)
        assert result is None

    with patch("src.connector.requests.get") as fake_get:
        fake_get.return_value.status_code = 500
        result = api_connection("https://example.com", 5)
        assert result is None

    with patch("src.connector.requests.get") as fake_get:
        fake_get.return_value.status_code = 429
        result = api_connection("https://example.com", 5)
        assert result is None

    with patch("src.connector.requests.get") as fake_get:
        fake_get.return_value.status_code = 600
        result = api_connection("https://example.com", 5)
        assert result is None

    with patch("src.connector.requests.get") as fake_get:
        fake_get.return_value.status_code = 200
        result = api_connection("https://example.com", 5)
        assert result is not None

    with patch("src.connector.requests.get", side_effect=requests.exceptions.Timeout):
        result = api_connection("https://example.com", 5)
        assert result is None

    with patch(
        "src.connector.requests.get", side_effect=requests.exceptions.ConnectionError
    ) as fake_get:
        fake_get.return_value.status_code = 200
        result = api_connection("", 5)
        assert result is None
