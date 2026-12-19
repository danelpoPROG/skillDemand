from src.stats import *
from src.db import *
from src.config import *
from src.filters import *
from src.charts import *
from src.menu import *
from src.arebitnow import *
from src.greenhouse import *
from concurrent.futures import ThreadPoolExecutor

timeout = 10
arbeitnow_address = "https://www.arbeitnow.com/api/job-board-api"
greenhouse_address = "https://boards-api.greenhouse.io/v1/boards/COMPANY/jobs?content=true"
max_pages = 5

db_path = "skill_demand.db"

json_path = "config.json"

config = load_config(json_path)
with ThreadPoolExecutor() as executor:
    ar_offers_task = executor.submit(ar_fetch_offers, arbeitnow_address, timeout, max_pages)
    gr_offers_task = executor.submit(gr_fetch_offers, greenhouse_address, timeout, config)
ar_offers = ar_offers_task.result()
gr_offers = gr_offers_task.result()

if not ar_offers and not gr_offers:
    print("Could not use the API for new offers, lets continue with the ones already saved")

languages = {}
for language in config["languages"]:
    languages[language]=0

database = create_database(db_path)
if database: 
    if ar_offers:
        keep_offers(database, ar_offers)
    if gr_offers:
        keep_offers (database, gr_offers)
    saved_offers = load_offers(database)
    keywords = config["keywords"]
    tech_offers = filter_offers(saved_offers, keywords, "title") 
    europe_countries = get_europe_countries(saved_offers, config)
    european_tech_offers = filter_offers(tech_offers, europe_countries, "location")
    print (f"Total tech offers: {len(european_tech_offers)}")
    analyze_demand(european_tech_offers,languages)
    print_ranking(european_tech_offers, languages)
    draw_stats(european_tech_offers, languages, "Tech Demand in Europe","ranking_Europe.png" )

    country_user = ask_country(config)
    country_synonyms= config["countries"][country_user]
    user_country_offers = filter_offers(european_tech_offers,country_synonyms,"location")
    print(f"Tech offers in {country_user}: {len(user_country_offers)}")
    analyze_demand(user_country_offers,languages)
    print_ranking(user_country_offers, languages)
    file_name =  country_user.replace(" ","_")
    draw_stats(user_country_offers, languages, f"Tech Demand in {country_user}",f"ranking_{file_name}.png" )
