from unittest.mock import patch
from unittest.mock import MagicMock
from src.greenhouse import gr_fetch_offers
import requests


def test_gr_api_down():
    fake_config = {"companies": ["a", "b", "c"]}
    with patch("src.greenhouse.api_connection") as fake_get:
        fake_get.return_value = None
        result = gr_fetch_offers(
            "https://boards-api.greenhouse.io/v1/boards/COMPANY/jobs?content=true",
            10,
            fake_config,
        )
        assert result == []
        assert fake_get.call_count == 3


def test_gr_one_page():
    fake_config = {"companies": ["a"]}
    fake_answer = MagicMock()
    fake_answer.json.return_value = {
        "jobs": [
            {
                "id": 123,
                "title": "Data Engineer",
                "company_name": "Acme",
                "location": {"name": "Dublin"},
                "content": "We use Python and SQL",
                "absolute_url": "https://example.com/job/123",
            }
        ]
    }
    with patch("src.greenhouse.api_connection") as fake_get:
        fake_get.return_value = fake_answer
        result = gr_fetch_offers(
            "https://boards-api.greenhouse.io/v1/boards/COMPANY/jobs?content=true",
            10,
            fake_config,
        )
        assert result == [
            {
                "slug": "greenhouse-123",
                "title": "Data Engineer",
                "company_name": "Acme",
                "location": "Dublin",
                "description": "We use Python and SQL",
                "url": "https://example.com/job/123",
            }
        ]
        assert fake_get.call_count == 1


def test_gr_middle_company_down():
    fake_config = {"companies": ["a", "b", "c"]}
    answer_a = MagicMock()
    answer_a.json.return_value = {
        "jobs": [
            {
                "id": 1,
                "title": "A",
                "company_name": "a",
                "location": {"name": "Dublin"},
                "content": "x",
                "absolute_url": "https://example.com/1",
            }
        ]
    }
    answer_c = MagicMock()
    answer_c.json.return_value = {
        "jobs": [
            {
                "id": 3,
                "title": "C",
                "company_name": "c",
                "location": {"name": "Zurich"},
                "content": "z",
                "absolute_url": "https://example.com/3",
            }
        ]
    }
    with patch("src.greenhouse.api_connection") as fake_get:
        fake_get.side_effect = [answer_a, None, answer_c]
        result = gr_fetch_offers(
            "https://boards-api.greenhouse.io/v1/boards/COMPANY/jobs?content=true",
            10,
            fake_config,
        )
        assert result == [
            {
                "slug": "greenhouse-1",
                "title": "A",
                "company_name": "a",
                "location": "Dublin",
                "description": "x",
                "url": "https://example.com/1",
            },
            {
                "slug": "greenhouse-3",
                "title": "C",
                "company_name": "c",
                "location": "Zurich",
                "description": "z",
                "url": "https://example.com/3",
            },
        ]
        assert fake_get.call_count == 3


def test_gr_middle_company_incorrect_answer():
    fake_config = {"companies": ["a", "b", "c"]}
    answer_a = MagicMock()
    answer_a.json.return_value = {
        "jobs": [
            {
                "id": 1,
                "title": "A",
                "company_name": "a",
                "location": {"name": "Dublin"},
                "content": "x",
                "absolute_url": "https://example.com/1",
            }
        ]
    }
    answer_b = MagicMock()
    answer_b.json.side_effect = requests.exceptions.JSONDecodeError(
        "Expecting value", "<html>", 0
    )
    answer_c = MagicMock()
    answer_c.json.return_value = {
        "jobs": [
            {
                "id": 3,
                "title": "C",
                "company_name": "c",
                "location": {"name": "Zurich"},
                "content": "z",
                "absolute_url": "https://example.com/3",
            }
        ]
    }
    with patch("src.greenhouse.api_connection") as fake_get:
        fake_get.side_effect = [answer_a, answer_b, answer_c]
        result = gr_fetch_offers(
            "https://boards-api.greenhouse.io/v1/boards/COMPANY/jobs?content=true",
            10,
            fake_config,
        )
        assert result == [
            {
                "slug": "greenhouse-1",
                "title": "A",
                "company_name": "a",
                "location": "Dublin",
                "description": "x",
                "url": "https://example.com/1",
            },
            {
                "slug": "greenhouse-3",
                "title": "C",
                "company_name": "c",
                "location": "Zurich",
                "description": "z",
                "url": "https://example.com/3",
            },
        ]
        assert fake_get.call_count == 3
