from src.filters import *

def test_filter_offers():
    offers = [
    {"title": "Backend Developer"},
    {"title": "Senior DATA Analyst"},
    {"title": "Senior SALES Manager"},
    {"title": "Marketing Manager"},
    {"title": "Data Engineer"},
    {"title": "Recruiter - Data & AI"},
    ]

    keywords = ["developer", "data", "backend"]
    blocklist = ["sales", "recruiter"]
    filtered_offers = filter_offers(offers, keywords, "title")
    filtered_offers = exclude_offers(filtered_offers, blocklist, "title")
    assert len(filtered_offers) == 3
    assert filtered_offers[0]["title"] == "Backend Developer"
    assert filtered_offers[1]["title"] == "Senior DATA Analyst"
    assert filtered_offers[2]["title"] == "Data Engineer"