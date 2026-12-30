import sqlite3
from datetime import date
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
        add_missing_columns(database)
        database.commit()
        return database
    except sqlite3.OperationalError as error:
        print(f"Database error: {error}")
        return None

def add_missing_columns(database):
    columns_names = []
    columns_db = database.execute("""PRAGMA table_info(offers)""").fetchall()
    for column in columns_db:
        columns_names.append(column["name"])
    missing_columns = ["first_seen", "last_seen"]
    for missing_column in missing_columns:
        if missing_column not in columns_names:
            database.execute(f"""
                ALTER TABLE offers 
                ADD COLUMN {missing_column} TEXT             
            """)
            database.commit()


def keep_offers(database, offers):  
    for offer in offers:
        database.execute(
            """INSERT INTO offers (slug, title, company_name, location, description, url, first_seen, last_seen) 
            VALUES (?,?,?,?,?,?,?,?)
            ON CONFLICT(slug) DO UPDATE SET last_seen = excluded.last_seen
            """ ,
            (offer["slug"], offer["title"], offer["company_name"], offer["location"], offer["description"], offer["url"], date.today().isoformat(), date.today().isoformat())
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