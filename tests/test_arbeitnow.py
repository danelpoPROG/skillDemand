from unittest.mock import patch
from unittest.mock import MagicMock
from src.arbeitnow import ar_fetch_offers
import requests


def test_ar_api_down():
    with patch("src.arbeitnow.api_connection") as fake_get:
        fake_get.return_value = None
        result = ar_fetch_offers("https://www.arbeitnow.com/api/job-board-api", 10, 5)
        assert result == []


def test_ar_one_page():
    fake_answer = MagicMock()
    fake_answer.json.return_value = {
        "data": [{"slug": "a"}, {"slug": "b"}],
        "links": {"next": None},
    }
    with patch("src.arbeitnow.api_connection") as fake_get:
        fake_get.return_value = fake_answer
        result = ar_fetch_offers("https://www.arbeitnow.com/api/job-board-api", 10, 5)
        assert result == [{"slug": "a"}, {"slug": "b"}]
        assert fake_get.call_count == 1


def test_ar_several_pages():
    page_1 = MagicMock()
    page_1.json.return_value = {
        "data": [{"slug": "a"}, {"slug": "b"}],
        "links": {"next": "https://example.com/page2"},
    }
    page_2 = MagicMock()
    page_2.json.return_value = {"data": [{"slug": "c"}], "links": {"next": None}}
    with patch("src.arbeitnow.api_connection") as fake_get:
        fake_get.side_effect = [page_1, page_2]
        result = ar_fetch_offers("https://www.arbeitnow.com/api/job-board-api", 10, 5)
        assert result == [{"slug": "a"}, {"slug": "b"}, {"slug": "c"}]
        assert fake_get.call_count == 2


def test_ar_incorrect_answer():
    page_1 = MagicMock()
    page_1.json.return_value = {
        "data": [{"slug": "a"}, {"slug": "b"}],
        "links": {"next": "https://example.com/page2"},
    }
    page_2 = MagicMock()
    page_2.json.side_effect = requests.exceptions.JSONDecodeError(
        "Expecting value", "<html>", 0
    )
    with patch("src.arbeitnow.api_connection") as fake_get:
        fake_get.side_effect = [page_1, page_2]
        result = ar_fetch_offers("https://www.arbeitnow.com/api/job-board-api", 10, 5)
        assert result == [{"slug": "a"}, {"slug": "b"}]
        assert fake_get.call_count == 2
