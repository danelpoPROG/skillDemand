from src.extractor import *
from src.connector import *
from src.stats import *
from src.db import *
from src.config import *

timeout = 10
address = "https://www.arbeitnow.com/api/job-board-api"
db_path = "skill_demand.db"
max_pages = 5
json_path = "config.json"

offers = fetch_offers(address, timeout, max_pages)
if offers: 
    config = load_config(json_path)
    languages = {}
    for language in config["languages"]:
        languages[language]=0
    database = create_database(db_path)
    if database: 
        keep_offers(database,offers)
        saved_offers = load_offers(database)
        print (f"There is a total of {len(saved_offers)} total offers")

        analyze_demand(saved_offers,languages)
        print_ranking(saved_offers, languages)





 