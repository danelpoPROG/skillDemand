from src.filters import filter_offers_title, exclude_offers, filter_offers_location


def test_filter_offers_title():
    offers = [
        {"title": "Backend Developer"},
        {"title": "Senior DATA Analyst"},
        {"title": "Senior SALES Manager"},
        {"title": "Marketing Manager"},
        {"title": "Data Engineer"},
        {"title": "Recruiter - Data & AI"},
    ]

    keywords = ["developer", "data", "backend"]
    filtered_offers = filter_offers_title(offers, keywords)
    assert len(filtered_offers) == 4
    assert filtered_offers[3]["title"] == "Recruiter - Data & AI"
    blocklist = ["sales", "recruiter"]
    filtered_offers = exclude_offers(filtered_offers, blocklist, "title")
    assert len(filtered_offers) == 3
    assert filtered_offers[0]["title"] == "Backend Developer"
    assert filtered_offers[1]["title"] == "Senior DATA Analyst"
    assert filtered_offers[2]["title"] == "Data Engineer"


def test_filter_offers_location():
    offers = [
        {"location": "London, UK"},
        {"location": "Kyiv, Ukraine"},
        {"location": "Dublin, Ireland"},
    ]
    locations = ["uk", "dublin"]
    filtered_offers = filter_offers_location(offers, locations)
    assert len(filtered_offers) == 2
    assert filtered_offers[0]["location"] == "London, UK"
    assert filtered_offers[1]["location"] == "Dublin, Ireland"
