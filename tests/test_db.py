from src.db import *

def test_keep_load_offers():
    db = create_database(":memory:")
    offers = [
    {"slug": "job-1", "title": "Backend Developer", "company_name": "Acme",
     "location": "Berlin", "description": "Python and SQL", "url": "https://example.com/1"},
    {"slug": "job-1", "title": "Backend Developer", "company_name": "Acme",
     "location": "Berlin", "description": "Python and SQL", "url": "https://example.com/1"},
    {"slug": "job-2", "title": "Backend Developer", "company_name": "Acme",
     "location": "Munich", "description": "Python and SQL", "url": "https://example.com/2"},
    {"slug": "job-3", "title": "Data Analyst", "company_name": "Globex",
     "location": "Dublin", "description": "SQL", "url": "https://example.com/3"},
    ]
    keep_offers(db, offers, "test")
    total = db.execute("SELECT COUNT(*) FROM offers").fetchone()[0]
    assert total == 3
    valid_offers = load_offers(db, 30)
    assert len(valid_offers) == 2
    assert "Berlin" in valid_offers[0]["location"]
    assert "Munich" in valid_offers[0]["location"]
