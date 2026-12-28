from src.filters import *

def test_filter_offers():
    offers = [
    {"title": "Backend Developer"},
    {"title": "Senior DATA Analyst"},
    {"title": "Marketing Manager"},
    ]

    words = ["developer", "data", "backend"]
    filtered_offers = filter_offers(offers, words, "title")
    assert len(filtered_offers) == 2
    assert filtered_offers[0]["title"] == "Backend Developer"
    assert filtered_offers[1]["title"] == "Senior DATA Analyst"