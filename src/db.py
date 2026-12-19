import sqlite3
def create_database(path): 
    try:
        database= sqlite3.connect(path)
        database.row_factory = sqlite3.Row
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

def keep_offers(database, offers):  
    for offer in offers:
        database.execute(
            "INSERT OR IGNORE INTO offers VALUES (?,?,?,?,?,?)",
            (offer["slug"], offer["title"], offer["company_name"], offer["location"], offer["description"], offer["url"])
        )
    database.commit()

def load_offers(database):
    total_offers = database.execute("""
        SELECT slug, title, company_name,
               GROUP_CONCAT(location, '; ') AS location,
               description, url
        FROM offers
        GROUP BY title, company_name
    """)
    return total_offers.fetchall()