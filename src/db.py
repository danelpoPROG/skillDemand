import sqlite3
def create_database(path):
    try:
        database= sqlite3.connect(path)
        database.execute("""
            CREATE TABLE IF NOT EXISTS offers(
                slug TEXT PRIMARY KEY,
                title TEXT,
                company_name TEXT,
                location TEXT,
                description TEXT,
                url TEXT                 
            )
        """)
        database.commit()
        return database
    except sqlite3.OperationalError as error:
        print(f"Database error: {error}")
        return None

def save_offers(database, offers):
    for offer in offers:
        database.execute(
            "INSERT OR IGNORE INTO offers VALUES (?,?,?,?,?,?)",
            (offer["slug"], offer["title"], offer["company_name"], offer["location"], offer["description"], offer["url"])
        )
    database.commit()

def count_offers(database):
    total_offers = database.execute(
        "SELECT COUNT(*) FROM offers"
    )
    return total_offers.fetchone()[0]