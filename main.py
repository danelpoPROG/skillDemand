from src.extractor import *
from src.connector import *
from src.stats import *
from src.db import *
from src.config import *
from src.filters import *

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
        keywords = config["keywords"]
        filtered_offers = filter_offers(saved_offers, keywords, "title")
        print (f"Total tech offers: {len(filtered_offers)}")

        analyze_demand(filtered_offers,languages)
        print_ranking(filtered_offers, languages)

        country = config["country"]
        country_synonyms= config["countries"][country]
        filtered_offers = filter_offers(filtered_offers,country_synonyms,"location")
        print(f"Tech offers in {country}: {len(filtered_offers)}")
        reset_values(languages)
        analyze_demand(filtered_offers,languages)
        print_ranking(filtered_offers, languages)