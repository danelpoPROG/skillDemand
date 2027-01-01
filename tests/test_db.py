from src.db import create_database, keep_offers, load_offers
from src.config import load_config


def test_keep_load_offers():
    db = create_database(":memory:")
    offers = [
        {
            "slug": "job-1",
            "title": "Backend Developer Java",
            "company_name": "Acme",
            "location": "Berlin",
            "description": "Python and SQL",
            "url": "https://example.com/1",
        },
        {
            "slug": "job-1",
            "title": "Backend Developer Java",
            "company_name": "Acme",
            "location": "Berlin",
            "description": "Python and SQL",
            "url": "https://example.com/1",
        },
        {
            "slug": "job-2",
            "title": "Backend Developer Java",
            "company_name": "Acme",
            "location": "Munich",
            "description": "Python and SQL",
            "url": "https://example.com/2",
        },
        {
            "slug": "job-3",
            "title": "Data Analyst",
            "company_name": "Globex",
            "location": "Dublin",
            "description": "SQL",
            "url": "https://example.com/3",
        },
    ]
    keep_offers(db, offers, "test")
    config = load_config("config.json")
    active_days = config["active_days"]
    db.execute("""
        UPDATE offers
        SET last_seen= '2020-12-12'
        WHERE slug = 'job-3'
    """)
    db.commit()
    total = db.execute("SELECT COUNT(*) FROM offers").fetchone()[0]
    assert total == 3
    valid_offers = load_offers(db, active_days)
    assert len(valid_offers) == 1
    assert "Berlin" in valid_offers[0]["location"]
    assert "Munich" in valid_offers[0]["location"]
