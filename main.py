from src.stats import create_skill_stats, analyze_demand, print_ranking
from src.db import create_database, keep_offers, load_offers
from src.config import load_config
from src.filters import (
    filter_offers_title,
    exclude_offers,
    get_europe_countries,
    filter_offers_location,
)
from src.charts import draw_stats
from src.menu import ask_country
from src.arbeitnow import ar_fetch_offers
from src.greenhouse import gr_fetch_offers
from concurrent.futures import ThreadPoolExecutor
import os

timeout = 10
arbeitnow_address = "https://www.arbeitnow.com/api/job-board-api"
greenhouse_address = (
    "https://boards-api.greenhouse.io/v1/boards/COMPANY/jobs?content=true"
)
max_pages = 5

db_path = "data/skill_demand.db"
languages_charts_folder = "data/charts/languages"
tools_charts_folder = "data/charts/tools"

json_path = "config.json"

if __name__ == "__main__":
    config = load_config(json_path)
    with ThreadPoolExecutor() as executor:
        ar_offers_task = executor.submit(
            ar_fetch_offers, arbeitnow_address, timeout, max_pages
        )
        gr_offers_task = executor.submit(
            gr_fetch_offers, greenhouse_address, timeout, config
        )
    ar_offers = ar_offers_task.result()
    gr_offers = gr_offers_task.result()

    if not ar_offers and not gr_offers:
        print(
            "Could not use the API for new offers, lets continue with the ones already saved"
        )

    languages = create_skill_stats(config["languages"])
    tools = create_skill_stats(config["tools"])
    active_days = config["active_days"]

    os.makedirs(languages_charts_folder, exist_ok=True)
    os.makedirs(tools_charts_folder, exist_ok=True)
    database = create_database(db_path)
    if database:
        if ar_offers:
            keep_offers(database, ar_offers, "Arbeitnow")
        if gr_offers:
            keep_offers(database, gr_offers, "Greenhouse")
        saved_offers = load_offers(database, active_days)

        keywords = config["keywords"]
        blocklist = config["blocklist"]
        tech_offers = filter_offers_title(saved_offers, keywords)
        tech_offers = exclude_offers(tech_offers, blocklist, "title")
        europe_countries = get_europe_countries(config)
        european_tech_offers = filter_offers_location(tech_offers, europe_countries)
        print(f"Total tech offers: {len(european_tech_offers)}")

        analyze_demand(european_tech_offers, languages, config["languages"])
        print_ranking(european_tech_offers, languages, "LANGUAGES")
        draw_stats(
            european_tech_offers,
            languages,
            "Programming languages demand in Europe",
            f"{languages_charts_folder}/ranking_Europe.png",
        )

        analyze_demand(european_tech_offers, tools, config["tools"])
        print_ranking(european_tech_offers, tools, "TOOLS")
        draw_stats(
            european_tech_offers,
            tools,
            "Tech tools demand in Europe",
            f"{tools_charts_folder}/ranking_Europe.png",
        )

        country_user = ask_country(config)
        country_synonyms = config["countries"][country_user]
        user_country_offers = filter_offers_location(
            european_tech_offers, country_synonyms
        )
        print(f"Tech offers in {country_user}: {len(user_country_offers)}")

        analyze_demand(user_country_offers, languages, config["languages"])
        print_ranking(user_country_offers, languages, "LANGUAGES")
        file_name = country_user.replace(" ", "_")
        draw_stats(
            user_country_offers,
            languages,
            f"Programming languages demand in {country_user}",
            f"{languages_charts_folder}/ranking_{file_name}.png",
        )

        analyze_demand(user_country_offers, tools, config["tools"])
        print_ranking(user_country_offers, tools, "TOOLS")
        draw_stats(
            user_country_offers,
            tools,
            f"Tech tools demand in {country_user}",
            f"{tools_charts_folder}/ranking_{file_name}.png",
        )
