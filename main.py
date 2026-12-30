from src.stats import *
from src.db import *
from src.config import *
from src.filters import *
from src.charts import *
from src.menu import *
from src.arbeitnow import *
from src.greenhouse import *
from concurrent.futures import ThreadPoolExecutor
import os

timeout = 10
arbeitnow_address = "https://www.arbeitnow.com/api/job-board-api"
greenhouse_address = "https://boards-api.greenhouse.io/v1/boards/COMPANY/jobs?content=true"
max_pages = 5

db_path = "data/skill_demand.db"
charts_folder = "data/charts"

json_path = "config.json"

config = load_config(json_path)
with ThreadPoolExecutor() as executor:
    ar_offers_task = executor.submit(ar_fetch_offers, arbeitnow_address, timeout, max_pages)
    gr_offers_task = executor.submit(gr_fetch_offers, greenhouse_address, timeout, config)
ar_offers = ar_offers_task.result()
gr_offers = gr_offers_task.result()

if not ar_offers and not gr_offers:
    print("Could not use the API for new offers, lets continue with the ones already saved")

languages = create_language_stats(config["languages"])

os.makedirs(charts_folder, exist_ok=True)
database = create_database(db_path)
if database: 
    if ar_offers:
        keep_offers(database, ar_offers)
    if gr_offers:
        keep_offers (database, gr_offers)
    saved_offers = load_offers(database)
    keywords = config["keywords"]
    blocklist = config["blocklist"]
    tech_offers = filter_offers_title(saved_offers, keywords) 
    tech_offers = exclude_offers(tech_offers, blocklist, "title")
    europe_countries = get_europe_countries(config)
    european_tech_offers = filter_offers_location(tech_offers, europe_countries)
    print (f"Total tech offers: {len(european_tech_offers)}")
    analyze_demand(european_tech_offers,languages, config["languages"])
    print_ranking(european_tech_offers, languages)
    draw_stats(european_tech_offers, languages, "Tech Demand in Europe",f"{charts_folder}/ranking_Europe.png" )

    country_user = ask_country(config)
    country_synonyms= config["countries"][country_user]
    user_country_offers = filter_offers_location(european_tech_offers,country_synonyms)
    print(f"Tech offers in {country_user}: {len(user_country_offers)}")
    analyze_demand(user_country_offers,languages, config["languages"])
    print_ranking(user_country_offers, languages)
    file_name =  country_user.replace(" ","_")
    draw_stats(user_country_offers, languages, f"Tech Demand in {country_user}",f"{charts_folder}/ranking_{file_name}.png" )
